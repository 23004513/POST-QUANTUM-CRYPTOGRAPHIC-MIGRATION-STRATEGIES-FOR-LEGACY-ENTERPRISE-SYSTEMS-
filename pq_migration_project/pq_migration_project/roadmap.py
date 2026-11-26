"""Source-evidence planning only. No source rewriting or unverified QES estimates."""
from collections import Counter
import html
import re
from priority import endpoint_clues, rank_tasks

NEEDS = 'Needs confirmation'
METHOD = re.compile(r'\b(?:public|protected|private)\s+(?:(?:static|final|synchronized|abstract)\s+)*(?:[\w<>\[\],.?]+\s+)?(\w+)\s*\([^;{}]*\)\s*(?:throws\s+[\w.,\s]+)?\{')


def source_evidence(code, offset, api, algorithm):
    """Bounded, redacted real source lines. Method recognition is lexical only."""
    # Strings are masked for brace matching; offsets/newlines remain stable.
    masked = re.sub(r'"(?:\\.|[^"\\])*"|\x27(?:\\.|[^\x27\\])*\x27', lambda m: re.sub(r'[^\n]', ' ', m[0]), code)
    method = None
    start = 0
    end = len(code)
    for match in METHOD.finditer(masked):
        if match.start() > offset: break
        depth = 1
        close = match.end()
        while close < len(masked) and depth:
            depth += (masked[close] == '{') - (masked[close] == '}')
            close += 1
        if match.end() <= offset < close:
            method, start, end = match[1], match.start(), close
    line = code.count('\n', 0, offset) + 1
    lines = code.splitlines()
    first, last = max(1, line - 1), min(len(lines), line + 2)
    # Preserve only the algorithm literal at this exact occurrence; mask every
    # other literal, including other same-line arguments and surrounding secrets.
    literal_start = code.find('"', offset) if algorithm != '<dynamic>' else -1
    literal_end = literal_start + len(algorithm) + 2
    def redact(match):
        return match[0] if match.start() == literal_start and match.end() == literal_end and match[0] == '"'+algorithm+'"' else '"[redacted]' + '\n'*match[0].count('\n') + '"'
    safe = re.sub(r'"(?:\\.|[^"\\])*"|\x27(?:\\.|[^\x27\\])*\x27', redact, code)
    safe_lines = safe.splitlines()
    snippet = '\n'.join(f'{i}: {safe_lines[i-1][:300]}' for i in range(first, last+1))
    if api == 'TLS configuration':
        # Configuration values may be unquoted secrets; only retain the key name.
        snippet = f'{line}: server.ssl.enabled = [value redacted]'
    prefix = masked[max(start, offset-120):offset]
    receiver = re.search(r'\b(\w+)\s*=\s*$', prefix)
    return dict(snippet=snippet, snippet_start_line=first,
                enclosing_method=method, context_confidence='lexical method boundary' if method else NEEDS,
                receiver=receiver[1] if receiver else None,
                endpoint_clues=endpoint_clues(code, start, method),
                source_offset=offset, scope_start_offset=start, scope_end_offset=end,
                scope_start_line=code.count('\n',0,start)+1,
                scope_end_line=code.count('\n',0,end)+1)


def attach_dependencies(findings, code):
    """Only recognize direct local key-generation -> initSign/initVerify chains.

    No import/name-only dependency guesses. Both producer and consumer must be
    in the same lexically identified method. Complex flows remain unconfirmed.
    """
    masked = re.sub(r'"(?:\\.|[^"\\])*"', lambda m: ' '*len(m[0]), code)
    for consumer in findings:
        if consumer['api'] != 'Signature': continue
        ce = consumer['source_evidence']
        if not ce['enclosing_method'] or not ce['receiver']: continue
        for producer in findings:
            pe = producer['source_evidence']
            if producer['api'] != 'KeyPairGenerator' or not pe['receiver']: continue
            if (pe['scope_start_line'], pe['scope_end_line']) != (ce['scope_start_line'], ce['scope_end_line']): continue
            if pe['scope_start_offset'] != ce['scope_start_offset']: continue
            scoped = masked[pe['source_offset']:pe['scope_end_offset']]
            gen = re.search(r'\b(\w+)\s*=\s*'+re.escape(pe['receiver'])+r'\.generateKeyPair\s*\(\s*\)',scoped)
            if not gen: continue
            use = re.search(r'\b'+re.escape(ce['receiver'])+r'\.(initSign|initVerify)\s*\(\s*'+re.escape(gen[1])+r'\.(getPrivate|getPublic)\s*\(\s*\)\s*\)',scoped)
            if not use or use.start() <= gen.end(): continue
            if pe['source_offset'] + use.start() <= ce['source_offset']: continue
            if re.search(r'\b'+re.escape(pe['receiver'])+r'\s*=(?!=)',scoped[:gen.start()]): continue
            after_consumer = masked[ce['source_offset']:pe['source_offset']+use.start()]
            if re.search(r'\b'+re.escape(ce['receiver'])+r'\s*=(?!=)',after_consumer): continue
            # Reassignment makes this small lexical model insufficient.
            between = scoped[gen.end():use.start()]
            if re.search(r'\b'+re.escape(gen[1])+r'\s*=(?!=)',between): continue
            consumer.setdefault('dependency_evidence',[]).append(dict(
                producer_line=producer['line'], producer_offset=pe['source_offset'], consumer_line=consumer['line'],
                path=consumer['path'], confidence='inferred from direct local variable flow',
                evidence=gen[0]+'; '+use[0]))


def family(algorithm):
    a = algorithm.upper()
    if 'RSA' in a: return 'RSA'
    if any(x in a for x in ('ECDSA','ECDH')) or a == 'EC': return 'EC'
    return a


def purpose(f):
    api = f['api']
    if f['category'] == 'unresolved': return 'resolve algorithm', 'low; API known, algorithm unresolved', api+' is detected, but its algorithm/provider must be resolved before selecting a migration.'
    if api == 'Signature': return 'signature', 'high for API purpose; runtime use unverified', 'Signature.getInstance is a signing/verification API.'
    if api == 'KeyAgreement': return 'key agreement', 'high for API purpose; runtime use unverified', 'KeyAgreement.getInstance establishes shared key material.'
    if api == 'Cipher' and 'RSA' in f['algorithm'].upper(): return 'RSA encryption or wrapping', 'medium; operation mode needs confirmation', 'Cipher requests RSA; encrypt/decrypt/wrap role must be checked.'
    if api in ('KeyPairGenerator','KeyFactory'): return 'key lifecycle', 'low for final key purpose', api+' creates or loads keys; signing versus key establishment is not established.'
    return 'resolve algorithm', 'low', 'The algorithm or its role is not statically resolved.'


def plan_details(role):
    common = ['Confirm deployed provider/library version, supported parameters and peer compatibility.',
              'Confirm ownership, key storage/rotation, protocol or serialized-format constraints and rollback policy.']
    if role == 'signature':
        return ('Evaluate ML-DSA or SLH-DSA only where the signature protocol and all verifiers support it; no direct string substitution.',
                ['Update the evidenced signature creation/verification calls and their key-loading interfaces.',
                 'Version signature encodings and coordinate signing and verifying consumers.'], common,
                ['Sign and verify representative payloads with the proposed provider; reject modified payloads, signatures and wrong keys.',
                 'Test existing signature verification during transition, unsupported algorithm rejection, key rotation, payload sizes and latency.'])
    if role == 'key agreement':
        return ('Evaluate a supported ML-KEM-based or hybrid protocol; confirm protocol and provider support first.',
                ['Redesign the evidenced key-agreement calls and peer handshake/KDF integration.'], common,
                ['Test two-peer shared-key establishment and authenticated negotiation, invalid encapsulations, downgrade rejection and interoperability.',
                 'Regression-test session resumption, timeouts, key rotation, latency and rollback.'])
    if role == 'RSA encryption or wrapping':
        return ('Evaluate an envelope redesign using supported ML-KEM key establishment and authenticated symmetric encryption; ML-KEM does not directly encrypt data.',
                ['Inspect encrypt/decrypt/wrap mode at the evidenced Cipher calls.', 'Version ciphertext/envelope formats and adapt key wrapping/unwrapping consumers.'], common,
                ['Round-trip representative payload sizes; reject altered ciphertext, invalid keys and invalid encapsulations.',
                 'Test legacy ciphertext recovery, format-version handling, key rotation and rollback without data loss.'])
    if role == 'key lifecycle':
        return (NEEDS+' — establish the key’s signing or key-establishment role before selecting a replacement.',
                ['Trace consumers of the evidenced key generation/loading calls.', 'After purpose confirmation, plan compatible generation, import/export, storage and rotation.'], common,
                ['Test key generation/import/export and error handling with the chosen provider after role confirmation.',
                 'Regression-test every confirmed key consumer and historical data/signatures.'])
    return (NEEDS+' — resolve the algorithm/provider before choosing a replacement.',
            ['Trace the algorithm expression and runtime configuration at each evidenced call.'], common,
            ['Exercise each supported configuration and record selected algorithms/providers.',
             'Test missing, unsupported and malformed algorithm configuration.'])


def build_roadmap(report):
    groups = {}
    for f in report['findings']:
        if f['category'] not in ('public-key-review','unresolved'): continue
        role, confidence, rationale = purpose(f)
        # Repeated operations in a file/family/role form one work package, not
        # a claim that this file represents a single deployed asset.
        key = (f['context'], f['path'], family(f['algorithm']), role)
        groups.setdefault(key,[]).append(f)
    tasks = []
    mapping = {}
    for key, findings in sorted(groups.items()):
        context, path, _, role = key
        replacement, changes, checks, tests = plan_details(role)
        algorithms = sorted({f['algorithm'] for f in findings})
        locations = [f"{f['path']}:{f['line']} ({f['api']}, method {f.get('source_evidence',{}).get('enclosing_method') or NEEDS})" for f in findings]
        changes = ['Review and adapt these evidenced components: '+ '; '.join(locations)] + changes
        tests = ['Add regression coverage for '+ '; '.join(locations)+'. Establish current behavior before changing these calls.'] + tests
        scope_action = ('Confirm these calls execute in the deployed application before scheduling migration.' if context.startswith('application')
                        else 'Preserve the lesson’s intended behavior; add a separate migrated example only if appropriate.' if context=='lesson/example'
                        else 'Confirm fixture purpose and maintain coverage for both legacy and migrated behavior; this is not a production vulnerability.')
        checks = [scope_action] + checks
        task = dict(task_id=f'M{len(tasks)+1:03d}', path=path, context=context,
                    kind='resolve evidence' if role in ('resolve algorithm','key lifecycle') else 'migration candidate', scope_action=scope_action,
                    title=f'{role.capitalize()}: '+', '.join(algorithms), algorithms=algorithms,
                    purpose=role, purpose_confidence=purpose(findings[0])[1], purpose_evidence=purpose(findings[0])[2],
                    replacement=replacement, components_to_change=changes, compatibility_checks=checks,
                    validation_tests=tests, dependencies=[], dependency_evidence=[], qes=NEEDS, target_date=NEEDS,
                    inventory_status=NEEDS+' — verify deployed assets, exposure, retention, criticality, lead time, effort, capacity and dependencies.',
                    evidence=[dict(finding_id=f['finding_id'],path=f['path'],line=f['line'],algorithm=f['algorithm'],api=f['api'],
                                   **f.get('source_evidence',dict(snippet='Needs confirmation — rescan ZIP to capture source evidence.'))) for f in findings])
        for f in findings: mapping[(path,f.get('source_evidence',{}).get('source_offset',f['finding_id']))]=task
        tasks.append(task)
    for key, findings in sorted(groups.items()):
        for f in findings:
            consumer = mapping[(f['path'],f.get('source_evidence',{}).get('source_offset',f['finding_id']))]
            for link in f.get('dependency_evidence',[]):
                producer = mapping.get((link['path'],link['producer_offset']))
                if producer and producer is not consumer and producer['context']==consumer['context']:
                    if producer['task_id'] not in consumer['dependencies']: consumer['dependencies'].append(producer['task_id'])
                    consumer['dependency_evidence'].append(link)
    # Kahn waves: only evidenced dependencies impose precedence. Unrelated tasks
    # share a wave; neither filename sort nor training scope implies priority.
    pending = list(tasks); complete = set(); wave = 1
    while pending:
        ready = [t for t in pending if set(t['dependencies']) <= complete]
        if not ready:
            for t in pending: t['sequence_wave']=None; t['order_status']='Needs confirmation — conflicting dependency evidence'
            break
        for t in ready:
            t['sequence_wave']=wave
            t['order_status']='Evidence-supported prerequisite order; confirm runtime flow' if t['dependencies'] else 'Needs confirmation — no proven prerequisites; no relative priority implied'
            complete.add(t['task_id']); pending.remove(t)
        wave += 1
    priority_order = rank_tasks(tasks, report)
    return dict(version='1.2', archive=report['archive'], tasks=tasks, priority_order=priority_order,
                scope_counts=dict(Counter(t['context'] for t in tasks)),
                note='Work packages group same-file, same-family, same-purpose findings. Deployment and asset boundaries need confirmation. Lessons/examples/tests are separate from production candidates. QES and dates require verified inventory; use the existing CSV planner.',
                training_application=report.get('training_application',False),
                ordering='Only evidenced direct local key flow creates prerequisite edges. Cross-file calls, aliases, dynamic dispatch and external dependencies need confirmation.')


def roadmap_markdown(roadmap):
    def safe(value): return html.escape(str(value)).replace('`','&#96;').replace('\n',' ')
    lines=['# Application-specific migration roadmap','',safe(roadmap['note']),'',safe(roadmap['ordering']),'']
    ranking=roadmap.get('priority_order')
    if ranking:
        lines += ['## Provisional migration priority','',ranking['production_status'],'',ranking['confirmation_note'],'',ranking['method'],'']
        for scope in ('possible production candidates','lessons/examples','tests'):
            lines += ['### '+scope,'']
            items=sorted([t for t in roadmap['tasks'] if t['priority']['scope']==scope],key=lambda t:t['priority']['order'] or 999999)
            if not items: lines += ['No tasks in this scope.','']
            for t in items:
                p=t['priority']
                lines += [f"- **{safe(p['label'])} — {t['task_id']}**: {safe(t['title'])}. Locations: "+'; '.join(safe(e['path'])+':'+str(e['line']) for e in t['evidence']),
                          '  Reason: '+safe(p['reason']), '  Strategy: '+safe(t['replacement']), '  Confirmations: '+safe(' '.join(p['confirmations_needed'])),'']
                lines += ['  Confidence: '+safe(p['confidence']), '  Production evidence: '+safe(p['production_evidence'])]
                lines += ['  Endpoint clue: '+safe(c['path'])+':'+str(c['line'])+' @'+safe(c['annotation']) for c in p['endpoint_clues']]+['']
        lines += [ranking['configuration_note']]+[safe(c['path'])+':'+str(c['line'])+' — '+safe(c['algorithm']) for c in ranking['configuration_clues']]+['']
    if roadmap.get('training_application'): lines += ['This archive identifies itself as training software. Preserve teaching objectives; findings do not establish production vulnerabilities.', '']
    if not roadmap['tasks']: lines += ['No public-key or unresolved algorithm findings were detected; this is not evidence of migration readiness.']
    for task in roadmap['tasks']:
        lines += [f"## {task['task_id']}: {safe(task['title'])}",'',
                  f"Scope: {safe(task['context'])}. QES: {task['qes']}. Date: {task['target_date']}.",
                  f"Purpose confidence: {safe(task['purpose_confidence'])}. Evidence: {safe(task['purpose_evidence'])}",
                  f"Replacement: {safe(task['replacement'])}",
                  f"Prerequisites: {', '.join(task['dependencies']) or NEEDS}. Wave: {task['sequence_wave'] or NEEDS}. {safe(task['order_status'])}",'']
        for e in task['evidence']:
            lines += [f"- {safe(e['path'])}:{e['line']} — {safe(e['algorithm'])} / {safe(e['api'])}; method: {safe(e.get('enclosing_method') or NEEDS)}", '<pre>'+html.escape(e['snippet'])+'</pre>']
        for heading,field in [('Components to change','components_to_change'),('Compatibility checks','compatibility_checks'),('Validation and regression tests','validation_tests')]:
            lines += ['',f'### {heading}','']+['- '+safe(x) for x in task[field]]
        if task['dependency_evidence']:
            lines += ['','Dependency evidence:']+['- '+safe(x['evidence']) for x in task['dependency_evidence']]
        lines += ['',safe(task['inventory_status']),'']
    return '\n'.join(lines)+'\n'
