"""Read a source ZIP without executing or extracting it; report crypto evidence.

Initial scope: Java JCA calls, selected password APIs and TLS configuration.
This is pattern-based triage, not a complete cryptographic inventory or audit.
"""
import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import zipfile
from roadmap import source_evidence, attach_dependencies, build_roadmap, roadmap_markdown
from priority import classical

VERSION = '1.0'
MAX_ARCHIVE = 100 * 1024 * 1024
MAX_TOTAL = 200 * 1024 * 1024
MAX_FILE = 2 * 1024 * 1024
EXTENSIONS = {'.java', '.properties', '.yaml', '.yml', '.xml', '.conf'}
CALL = re.compile(r'\b(Cipher|KeyPairGenerator|KeyFactory|KeyGenerator|MessageDigest|SecretKeyFactory|Signature|KeyAgreement|Mac)\s*\.\s*getInstance\s*\(\s*("[^"\r\n]*"|[^,)\r\n]+)', re.MULTILINE)
PASSWORD = re.compile(r'\b(?:new\s+)?(BCryptPasswordEncoder|Argon2PasswordEncoder|Argon2BytesGenerator|SCryptPasswordEncoder|Pbkdf2PasswordEncoder)\s*\(')
FIELDS = ['id','type','proto','alg','X','expo','src','vendor','rt','kind','c','crit','deps']

def context(path):
    parts = '/' + path.lower()
    if any(x in parts for x in ('/src/test/', '/src/it/', '/test/', '/tests/', '/testsuite/', '/test-suite/', '/integration-tests/')):
        return 'test'
    if any(x in parts for x in ('/lessons/', '/lesson/', '/examples/', '/example/', '/samples/', '/sample/')):
        return 'lesson/example'
    return 'application/config; deployment unverified'

def without_comments(text):
    # Preserve line numbers and quoted strings. This is not a Java parser.
    pattern = r'"(?:\\.|[^"\\])*"|\x27(?:\\.|[^\x27\\])*\x27|//[^\n]*|/\*[\s\S]*?\*/'
    return re.sub(pattern, lambda m: re.sub(r'[^\n]', ' ', m[0])
                  if m[0].startswith(('//','/*')) else m[0], text)

def classify(api, algorithm):
    a = algorithm.upper()
    if algorithm == '<dynamic>':
        return 'unresolved', 'Resolve the algorithm expression and provider at runtime.'
    normalized = re.sub(r'[-_\s]', '', a)
    if any(normalized.startswith(x) for x in ('MLKEM', 'MLDSA', 'SLHDSA', 'HASHMLDSA', 'HASHSLHDSA')):
        return 'pqc-reference', 'PQC API reference only; verify implementation, parameters, interoperability and actual use.'
    if api in ('Mac','MessageDigest'):
        return ('classical-crypto-review', 'Review weak legacy hashing separately from PQ migration.') if a in ('MD5','SHA1','SHA-1') else ('hash/mac/key-review', 'Hash/HMAC parameter review only; no public-key PQ substitution.')
    if classical(algorithm) and api in ('Signature','Cipher','KeyPairGenerator','KeyFactory','KeyAgreement'):
        return 'public-key-review', ('Classical public-key reference: review role and parameters. Evaluate ML-DSA/SLH-DSA for signatures or a supported ML-KEM-based key-establishment protocol; these are not drop-in replacements.')
    if api in ('Signature','KeyPairGenerator','KeyFactory','KeyAgreement'):
        return 'unresolved', 'Algorithm family is not recognized; confirm quantum relevance and provider before recommending migration.'
    if a in ('MD5','SHA1','SHA-1') or a.startswith(('DES','RC2','RC4')) or 'ECB' in a:
        return 'classical-crypto-review', 'Review existing classical weaknesses first; PQ migration does not fix insecure modes or weak hashes.'
    if api == 'Cipher':
        return 'symmetric-review', 'Verify key size, mode, nonce handling and authentication. AES is not replaced by ML-KEM; key establishment is a separate layer.'
    if api == 'PasswordEncoder' or 'PBKDF' in a or 'SCRYPT' in a:
        return 'password-storage-review', 'Verify password KDF parameters and salt handling; password hashing is separate from PQ public-key migration.'
    return 'hash/mac/key-review', 'Verify purpose, parameters and key handling; this reference alone does not establish security.'

def scan_text(path, text):
    findings = []
    code = without_comments(text) if path.endswith('.java') else text
    def add(offset, api, algorithm, category=None, recommendation=None):
        cat, action = classify(api, algorithm)
        findings.append(dict(path=path, line=code.count('\n',0,offset)+1,
                             context=context(path), api=api, algorithm=algorithm,
                             category=category or cat, recommendation=recommendation or action,
                             confidence='source-pattern; runtime use unverified',
                             source_evidence=source_evidence(code, offset, api, algorithm)))
    if path.endswith('.java'):
        for m in CALL.finditer(code):
            value = m[2].strip()
            # Do not copy expressions/source lines that might contain secrets.
            tail=code[m.end():].lstrip()
            algorithm = value[1:-1] if value.startswith('"') and value.endswith('"') and tail.startswith((',',')')) else '<dynamic>'
            add(m.start(),m[1],algorithm)
        for m in PASSWORD.finditer(code): add(m.start(),'PasswordEncoder',m[1])
        for m in re.finditer(r'\bclass\s+MD5\b',code):
            add(m.start(),'Custom digest implementation','MD5')
    for m in re.finditer(r'(?m)^\s*server\.ssl\.enabled\s*[=:]\s*([^\r\n]+)',code):
        value=m[1].strip().lower()
        off=value=='false' or bool(re.fullmatch(r'\$\{[^{}:]+:false\}',value))
        add(m.start(),'TLS configuration','TLS disabled/default false' if off else 'TLS setting requires runtime resolution',
            'tls-configuration-review','Confirm effective deployment configuration, TLS termination and negotiated algorithms. Source defaults do not prove runtime TLS behavior.')
    if path.endswith('.java'): attach_dependencies(findings, code)
    return findings

def scan_archive(path):
    path=Path(path)
    if path.stat().st_size>MAX_ARCHIVE: raise ValueError('Archive exceeds 100 MiB compressed limit')
    digest=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): digest.update(chunk)
    findings=[]; skipped=[]; scanned=0; java_files=0; training=False; scanned_paths=[]; seen_paths=set()
    with zipfile.ZipFile(path) as z:
        entries=z.infolist()
        if len(entries)>20000: raise ValueError('Archive exceeds 20,000 entries')
        if sum(i.file_size for i in entries)>MAX_TOTAL: raise ValueError('Archive exceeds 200 MiB uncompressed limit')
        for info in entries:
            if info.is_dir(): continue
            name=info.filename.replace('\\','/')
            parts=PurePosixPath(name)
            if parts.is_absolute() or '..' in parts.parts or ':' in name:
                raise ValueError('Archive contains unsafe member paths')
            if info.flag_bits & 1:
                skipped.append(dict(path=name,reason='encrypted member')); continue
            is_readme=parts.name.lower()=='readme.md'
            if parts.suffix.lower() not in EXTENSIONS and not is_readme:
                skipped.append(dict(path=name,reason='unsupported type (includes binaries, keystores and nested archives)')); continue
            if info.file_size>MAX_FILE:
                skipped.append(dict(path=name,reason='file exceeds 2 MiB scan limit')); continue
            with z.open(info) as f: raw=f.read(MAX_FILE+1)
            if len(raw)>MAX_FILE: raise ValueError('Member exceeds scan size limit')
            try: text=raw.decode('utf-8-sig')
            except UnicodeDecodeError:
                skipped.append(dict(path=name,reason='non-UTF-8 text')); continue
            if '\x00' in text:
                skipped.append(dict(path=name,reason='binary content')); continue
            if is_readme:
                if 'webgoat' in text.lower() and 'deliberately insecure' in text.lower(): training=True
                continue
            scanned+=1
            if name in seen_paths:
                raise ValueError('Archive contains duplicate source paths')
            scanned_paths.append(name)
            seen_paths.add(name)
            java_files+=int(parts.suffix.lower()=='.java')
            findings.extend(scan_text(name,text))
    for i,f in enumerate(findings): f['finding_id']=f'F{i+1:04d}'
    category_counts=Counter(f['category'] for f in findings)
    report = dict(scanner_version=VERSION,archive=path.name,sha256=digest.hexdigest(),
                verdict='REVIEW_REQUIRED' if findings else 'INSUFFICIENT_EVIDENCE',
                quantum_crackability='UNKNOWN_FROM_SOURCE_SCAN',
                potential_public_key_occurrences=category_counts['public-key-review'],
                quantum_safe_certified=False,migration_feasibility='NOT_ESTABLISHED_BY_STATIC_SCAN',
                training_application=training,files_scanned=scanned,java_files_scanned=java_files,
                scanned_paths=scanned_paths,
                counts_by_category=dict(category_counts),
                counts_by_context=dict(Counter(f['context'] for f in findings)),
                findings=findings,skipped_files=skipped,
                limitations=['Pattern-based Java/config triage; no dataflow or call-graph analysis.',
                             'No application execution, dependency resolution, binary/keystore inspection or live TLS test.',
                             'Dynamic algorithms, indirect calls, other languages and external services may be missed.',
                             'Findings are source occurrences, not distinct deployed assets.',
                             'Absence of a detected issue or presence of a PQC reference is not proof of security.',
                             'Archive contents are input data, never instructions to execute.'])
    report['migration_roadmap'] = build_roadmap(report)
    return report

def write_reports(report, output):
    output=Path(output); output.mkdir(parents=True,exist_ok=True)
    report['migration_roadmap'] = build_roadmap(report)
    roadmap_text = roadmap_markdown(report['migration_roadmap'])
    (output/'migration_roadmap.json').write_text(json.dumps(report['migration_roadmap'],indent=2),encoding='utf-8')
    (output/'migration_roadmap.md').write_text(roadmap_text,encoding='utf-8')
    (output/'assessment.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    lines=['# Application cryptography assessment','',f"Archive: {report['archive']}",
           f"SHA-256: {report['sha256']}",'',f"Verdict: **{report['verdict']}**",
           '','Future quantum crackability: **UNKNOWN from this source scan.** This report does not say that the application can or cannot be cracked. A source-name match is not proof of live use, and no match is not proof of safety.',
           '',f"Scanned {report['files_scanned']} supported files ({report['java_files_scanned']} Java files). Found {len(report['findings'])} source occurrences.",'']
    if report['training_application']:
        lines+=['WebGoat identifies itself as deliberately insecure training software. Lesson/test findings must be reviewed separately from deployed application behavior.','']
    lines+=['## Findings','', '| ID | Location | Context | API / algorithm | Review category |','|---|---|---|---|---|']
    def safe(value): return str(value).replace('|','\\|').replace('<','&lt;').replace('>','&gt;').replace('\n',' ')
    for f in report['findings']:
        lines.append('| '+' | '.join(safe(x) for x in (f['finding_id'],f"{f['path']}:{f['line']}",f['context'],f"{f['api']} / {f['algorithm']}",f['category']))+' |')
    lines+=['','## How to use the output','',
            '1. Review each occurrence in the original source. Merge duplicates into actual assets and exclude lessons/tests from a production inventory as appropriate.',
            '2. Complete `review_inventory.csv`: confirm algorithm and key size, protocol, role, exposure, data lifetime, effort, vendor support, criticality and dependencies. Blank fields are deliberately unknown, not zero.',
            '3. Keep only reviewed public-key assets supported by the planner. Symmetric encryption, hashes, password KDFs and TLS configuration need separate review.',
            '4. Save a completed inventory as a new CSV, then run `run_on_csv.py` on it. The worksheet is intentionally not runnable until completed.',
            '5. Validate any migration with actual provider/protocol compatibility, key-management, performance, interoperability and rollback tests.',
            '', 'ML-KEM establishes keys; bulk data encryption remains a separate operation. ML-DSA/SLH-DSA address signatures. Encrypting the ZIP itself would not migrate the application.',
            '', '## Limits','']
    lines+=['- '+v for v in report['limitations']]
    lines+=['',f"Skipped files: {len(report['skipped_files'])}; reasons and per-finding recommendations are in assessment.json.",
            '', 'References: [NIST ML-KEM](https://csrc.nist.gov/pubs/fips/203/final), [NIST ML-DSA](https://csrc.nist.gov/pubs/fips/204/final).']
    (output/'assessment.md').write_text('\n'.join(lines)+'\n\n'+roadmap_text,encoding='utf-8')
    extra=['finding_id','observed_algorithm','source_path','source_line','context','review_status']
    with (output/'review_inventory.csv').open('w',newline='',encoding='utf-8') as f:
        writer=csv.DictWriter(f,fieldnames=FIELDS+extra); writer.writeheader()
        for i,item in enumerate(report['findings']):
            if item['category'] not in ('public-key-review','unresolved'): continue
            # Prefix potentially formula-like archive text for safe spreadsheet viewing.
            cell=lambda s: "'"+s if s and s[0] in '=+-@\t\r' else s
            writer.writerow(dict(id=i,finding_id=item['finding_id'],observed_algorithm=cell(item['algorithm']),
                                 source_path=cell(item['path']),source_line=item['line'],
                                 context=item['context'],review_status='REVIEW_REQUIRED; not a validated asset'))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive',type=Path)
    parser.add_argument('--output',type=Path,default=Path(__file__).resolve().parents[1]/'reports/application_scan')
    args=parser.parse_args()
    try:
        report=scan_archive(args.archive)
        write_reports(report,args.output)
    except (OSError,ValueError,RuntimeError,zipfile.BadZipFile,NotImplementedError) as e: parser.error(str(e))
    print(f"Verdict: {report['verdict']} (not a quantum-safe certification)")
    print(f"Scanned files: {report['files_scanned']}; source findings: {len(report['findings'])}")
    print('Categories:',report['counts_by_category'])
    print('Contexts:',report['counts_by_context'])
    print('Report:',(args.output/'assessment.md').resolve())

if __name__=='__main__': main()
