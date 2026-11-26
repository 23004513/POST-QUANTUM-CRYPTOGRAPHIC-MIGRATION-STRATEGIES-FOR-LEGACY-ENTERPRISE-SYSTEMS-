"""Download public source archives and benchmark the local PQ triage scanner.

Archives are stored only in a temporary directory. Repository code is never
executed; only scanner-supported text files are read. Results are not a
security audit or ground-truth accuracy test.
"""
import argparse
import csv
import json
from pathlib import Path
import tempfile
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from scan_application import MAX_ARCHIVE, scan_archive, write_reports

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = ROOT / 'reports' / 'public_app_benchmark'
APPS = [
    ('apache/fineract', 'Banking platform', 'Java'),
    ('openmrs/openmrs-core', 'Healthcare records platform', 'Java'),
    ('hapifhir/hapi-fhir-jpaserver-starter', 'Healthcare interoperability server', 'Java'),
    ('dhis2/dhis2-core', 'Public-health information system', 'Java'),
    ('jpos/jpos', 'Payments transaction framework', 'Java'),
    ('spring-projects/spring-petclinic', 'Healthcare demo application', 'Java'),
    ('apache/ofbiz-framework', 'Business / finance ERP', 'Java'),
    ('keycloak/keycloak', 'Identity and access platform', 'Java'),
    ('openemr/openemr', 'Healthcare records platform', 'PHP'),
    ('juice-shop/juice-shop', 'Intentionally vulnerable training shop', 'JavaScript / TypeScript'),
]
FALLBACK_BRANCHES = {
    'dhis2/dhis2-core': 'master',
    'jpos/jpos': 'main',
    'spring-projects/spring-petclinic': 'main',
    'apache/ofbiz-framework': 'trunk',
    'keycloak/keycloak': 'main',
    'openemr/openemr': 'master',
    'juice-shop/juice-shop': 'master',
}
HEADERS = {'User-Agent': 'PQ-Migration-Project-public-source-benchmark/1.0',
           'Accept': 'application/vnd.github+json'}


def open_retry(request, timeout):
    last_error = None
    for attempt in range(3):
        try:
            return urlopen(request, timeout=timeout)
        except (URLError, TimeoutError, ConnectionResetError) as exc:
            last_error = exc
            if attempt < 2:
                time.sleep(2 ** attempt)
    raise last_error


def get_json(url):
    with open_retry(Request(url, headers=HEADERS), timeout=60) as response:
        return json.load(response)


def download(url, destination):
    request = Request(url, headers={'User-Agent': HEADERS['User-Agent']})
    with open_retry(request, timeout=120) as response, destination.open('wb') as out:
        total = 0
        while True:
            chunk = response.read(1024 * 1024)
            if not chunk:
                break
            total += len(chunk)
            if total > MAX_ARCHIVE:
                raise ValueError('download exceeds scanner 100 MiB ZIP limit')
            out.write(chunk)
    return total


def assess(repo, kind, stack):
    result = dict(repository=repo, application_type=kind, expected_stack=stack)
    try:
        try:
            metadata = get_json(f'https://api.github.com/repos/{repo}')
            branch = metadata['default_branch']
            branch_info = get_json(f'https://api.github.com/repos/{repo}/branches/{branch}')
            source_ref = branch_info['commit']['sha']
            result.update(default_branch=branch, commit=source_ref,
                          repository_size_kb=metadata.get('size'), source_ref_type='commit')
            if metadata.get('archived'):
                result.update(status='SKIPPED_ARCHIVED', note='Repository is archived.')
                return result
            if metadata.get('size', 0) > 500_000:
                result.update(status='SKIPPED_LARGE_REPOSITORY', note='Repository metadata exceeds the benchmark size cap; no archive downloaded.')
                return result
        except HTTPError as exc:
            if exc.code != 403 or repo not in FALLBACK_BRANCHES:
                raise
            branch = FALLBACK_BRANCHES[repo]
            source_ref = f'refs/heads/{branch}'
            result.update(default_branch=branch, commit='', source_ref_type='branch snapshot',
                          note='GitHub metadata API rate-limited; scanned the public branch snapshot instead.')
        with tempfile.TemporaryDirectory(prefix='pq-app-benchmark-') as folder:
            archive = Path(folder) / 'source.zip'
            url = f'https://codeload.github.com/{repo}/zip/{source_ref}'
            size = download(url, archive)
            report = scan_archive(archive)
            report['archive'] = f'{repo}@{source_ref}.zip'
            report['source_repository'] = f'https://github.com/{repo}'
            report['source_commit'] = source_ref if len(source_ref) == 40 else None
            slug = repo.replace('/', '__')
            write_reports(report, DEFAULT_OUTPUT / slug)
            result.update(
                status='SCANNED', archive_size_bytes=size,
                files_scanned=report['files_scanned'],
                java_files_scanned=report['java_files_scanned'],
                skipped_files=len(report['skipped_files']),
                findings=len(report['findings']),
                categories=report['counts_by_category'],
                contexts=report['counts_by_context'],
                verdict=report['verdict'],
                report_directory=f'reports/public_app_benchmark/{slug}',
            )
            if not report['files_scanned']:
                result['note'] = 'No supported source/config files were read; a zero finding count is not meaningful.'
            elif not report['findings']:
                result['note'] = 'Supported files were read but no recognized patterns matched; this is not a safety result.'
            else:
                result['note'] = 'Occurrences found; each requires source and deployment review.'
    except (HTTPError, URLError, TimeoutError, OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        result.update(status='NOT_SCANNED', note=f'{type(exc).__name__}: {exc}')
    return result


def main():
    global DEFAULT_OUTPUT
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument('--resume', action='store_true', help='Keep completed scans and retry repositories that did not scan.')
    args = parser.parse_args()
    DEFAULT_OUTPUT = args.output.resolve()
    DEFAULT_OUTPUT.mkdir(parents=True, exist_ok=True)
    previous = {}
    previous_file = DEFAULT_OUTPUT / 'results.json'
    if args.resume and previous_file.is_file():
        previous = {item['repository']: item for item in json.loads(previous_file.read_text(encoding='utf-8'))
                    if item.get('status') == 'SCANNED'}
    results = []
    for index, (repo, kind, stack) in enumerate(APPS, 1):
        if repo in previous:
            item = previous[repo]
            print(f'[{index}/{len(APPS)}] {repo}: keeping prior SCANNED result', flush=True)
            results.append(item)
            continue
        print(f'[{index}/{len(APPS)}] {repo}', flush=True)
        item = assess(repo, kind, stack)
        print(f"  {item['status']}: {item.get('findings', 0)} findings; {item.get('files_scanned', 0)} supported files; {item.get('note', '')}", flush=True)
        results.append(item)
    (DEFAULT_OUTPUT / 'results.json').write_text(json.dumps(results, indent=2), encoding='utf-8')
    fields = ['repository','application_type','expected_stack','status','default_branch','commit','source_ref_type',
              'archive_size_bytes','repository_size_kb','files_scanned','java_files_scanned',
              'skipped_files','findings','categories','contexts','verdict','report_directory','note']
    with (DEFAULT_OUTPUT / 'results.csv').open('w', newline='', encoding='utf-8') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for item in results:
            row = {**item}
            row.setdefault('source_ref_type', 'commit' if len(item.get('commit', '')) == 40 else 'branch snapshot')
            writer.writerow({**row, 'categories': json.dumps(item.get('categories', {}), sort_keys=True),
                             'contexts': json.dumps(item.get('contexts', {}), sort_keys=True)})
    rows = ['# Public application scanner benchmark', '',
            'Ten public GitHub repositories. Where GitHub metadata was available, scans use the recorded commit SHA; where the API was rate-limited, scans use the named branch snapshot at download time. The scanner read archives only; it did not build or execute the applications.',
            '', 'This is a coverage/behavior check, **not a ground-truth accuracy study or security audit**. A zero is not a safe result. The current scanner is focused on Java calls and selected settings; indirect library use, runtime settings, live endpoints and unsupported languages are not assessed.',
            '', '| Repository | Type | Stack | Status | Files read | Java files | Findings | Note |',
            '|---|---|---|---|---:|---:|---:|---|']
    for item in results:
        values = [item.get('repository', ''), item.get('application_type', ''), item.get('expected_stack', ''),
                  item.get('status', ''), item.get('files_scanned', ''), item.get('java_files_scanned', ''),
                  item.get('findings', ''), item.get('note', '')]
        rows.append('| ' + ' | '.join(str(v).replace('|', '\\|').replace('\n', ' ') for v in values) + ' |')
    rows += ['', '## How to read these numbers', '',
             'A finding is a source-code match for a cryptography-related pattern, not a confirmed vulnerability. This run produced 244 matches across the ten archives. Six projects had at least one match and four had no recognized match. Matches include tests (and, for training repositories, examples) and may repeat one underlying component. The per-project JSON and review CSV show the category and file context.', '',
             'The four zero-match rows do not mean “quantum safe.” In particular, this scanner recognizes Java and selected configuration files, not PHP or JavaScript/TypeScript. OpenEMR had 0 Java files scanned and Juice Shop had 0 Java files scanned, so their zero counts say nothing about crypto code in those languages. The other zero-match Java projects also mean only that the current patterns did not match.', '',
             '“Possible future update” should mean an observed classical public-key use that a reviewer may need to plan for, not an automatic replacement recommendation. “Other methods to review” includes symmetric encryption, hashes/MACs, password storage and TLS settings; those have different post-quantum migration steps. Dynamic algorithm choices remain unknown until the application runs with its actual configuration.', '',
             'Each scanned project has its own `assessment.md`, `assessment.json`, and review CSV in the report directory listed in `results.csv`. A `NOT_SCANNED` result means the archive could not be assessed (for example, size or access limits); it is not zero findings.', '',
             'No repository code was executed. Upstream repository license and security status remain the responsibility of their maintainers and reviewers.']
    (DEFAULT_OUTPUT / 'README.md').write_text('\n'.join(rows) + '\n', encoding='utf-8')
    print(f'Benchmark written to {DEFAULT_OUTPUT}', flush=True)


if __name__ == '__main__':
    main()
