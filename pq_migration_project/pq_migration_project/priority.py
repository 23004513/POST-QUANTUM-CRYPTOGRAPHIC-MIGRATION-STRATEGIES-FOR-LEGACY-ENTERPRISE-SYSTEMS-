"""Deterministic source-evidence ordering, never a risk score or schedule."""
import re

METHOD = ('Source-only policy v1: keep scopes separate. Within each scope, known classical '
          'public-key operations with an identifiable purpose precede key-lifecycle investigation, '
          'while unresolved algorithms remain unranked pending confirmation. Within the same class, directly annotated endpoint methods '
          'precede calls without that clue. These are investigation/migration preparation priorities, '
          'not measured risk. Promote prerequisites to the earliest dependent tier and order them '
          'first. Equal evidence stays tied. Filenames and occurrence counts never break ties. '
          'No criticality, retention, internet exposure, effort, QES or dates are inferred.')


def endpoint_clues(code, start, method):
    if not method: return []
    # Only annotations immediately preceding the enclosing method declaration.
    prefix = code[max(0,start-1500):start]
    prefix = re.sub(r'"(?:\\.|[^"\\])*"',lambda m:re.sub(r'[^\n]',' ',m[0]),prefix)
    prefix = prefix[max(prefix.rfind('}'),prefix.rfind(';'),prefix.rfind('{'))+1:]
    return [dict(kind='endpoint annotation', annotation=m[1],
                 line=code.count('\n',0,start-len(prefix)+m.start())+1,
                 confidence='source clue; deployment and external reachability unverified')
            for m in re.finditer(r'@(?:[\w]+\.)*(GetMapping|PostMapping|PutMapping|DeleteMapping|PatchMapping|RequestMapping|GET|POST|PUT|DELETE|PATCH)\b',prefix)]


def classical(algorithm):
    a=algorithm.upper()
    return (a in {'RSA','EC','ECDH','DH','DIFFIEHELLMAN','DSA','ECDSA','EDDSA','ED25519','ED448','X25519','X448','XDH','RSASSA-PSS'}
            or a.startswith('RSA/') or bool(re.fullmatch(r'(?:SHA[\w/-]*|MD[245])WITH(?:RSA|ECDSA|DSA)(?:ANDMGF1)?',a)))


def rank_tasks(tasks, report):
    for task in tasks:
        scope = 'lessons/examples' if task['context']=='lesson/example' else 'tests' if task['context']=='test' else 'possible production candidates'
        clues=[dict(path=e['path'],**c) for e in task['evidence'] for c in e.get('endpoint_clues',[])]
        known=all(classical(a) for a in task['algorithms'])
        role=task['purpose']
        tier=0 if known and role in ('signature','key agreement','RSA encryption or wrapping') else 1 if known else 2
        key=(tier,0 if clues else 1)
        reason = ('Known classical public-key algorithm with an identifiable '+role+' purpose.' if tier==0 else
                  'Known classical key material, but its final use needs investigation.' if tier==1 else
                  'Algorithm or quantum relevance unresolved; confirm before selecting a migration.')
        reason += (' Direct endpoint-method annotation provides a source-level exposure clue; it does not establish internet exposure.' if clues else
                   'No directly associated endpoint annotation was detected; this is not evidence of no exposure.')
        task['priority']=dict(scope=scope, order=None, tied=False, label='Priority needs confirmation',
            reason=reason, evidence_key=list(key), effective_key=list(key), endpoint_clues=clues,
            quantum_relevance='classical public-key candidate' if known else 'Needs confirmation',
            production_evidence='Test/educational path; not a confirmed production asset.' if scope!='possible production candidates' else
                                'Application source path only; deployed execution is unverified.',
            confidence='provisional source evidence; deployment and business priority unverified',
            confirmations_needed=['Confirm deployed execution and asset ownership.', 'Confirm actual algorithm, purpose and provider.',
                                  'Confirm endpoint reachability, authentication and deployment configuration.',
                                  'Confirm runtime dependencies and compatibility before rollout.',
                                  'Supply verified retention, criticality, exposure and effort only if using the optional QES planner.'])
    by_id={t['task_id']:t for t in tasks}
    for scope in ('possible production candidates','lessons/examples','tests'):
        scoped=[t for t in tasks if t['priority']['scope']==scope and t['priority']['quantum_relevance']!='Needs confirmation']
        # Back-propagate the strongest dependent priority to its prerequisites.
        for _ in scoped:
            changed=False
            for task in scoped:
                for dep in task['dependencies']:
                    parent=by_id.get(dep)
                    if parent and parent['priority']['scope']==scope and parent['priority']['effective_key']>task['priority']['effective_key']:
                        parent['priority']['effective_key']=task['priority']['effective_key'][:]; changed=True
            if not changed: break
        pending=scoped[:]; complete=set(); order=1
        while pending:
            ready=[t for t in pending if set(t['dependencies'])<=complete]
            if not ready:
                for t in pending: t['priority']['reason']+=' Dependency cycle or missing/out-of-scope prerequisite prevents reliable ordering.'
                break
            best=min(t['priority']['effective_key'] for t in ready)
            batch=[t for t in ready if t['priority']['effective_key']==best]
            for task in batch:
                p=task['priority']; p.update(order=order,tied=len(batch)>1)
                p['label']=f'Priority {order}'+(' — tied; relative priority needs confirmation' if len(batch)>1 else ' — provisional')
                if p['effective_key']!=p['evidence_key']: p['reason']+=' Promoted because an earlier-tier task depends on this work package.'
                if task['dependencies']: p['reason']+=' Scheduled after evidenced prerequisites: '+', '.join(task['dependencies'])+'. Confirm this local source flow at runtime.'
                complete.add(task['task_id']); pending.remove(task)
            order+=1
    return dict(method=METHOD, confirmed_production_count=0,
                production_status='No confirmed production PQ migration candidates',
                confirmation_note='A source ZIP alone cannot confirm production deployment. Possible candidates are provisional; empty confirmed scope is not a safety verdict.',
                configuration_clues=[dict(path=f['path'],line=f['line'],algorithm=f['algorithm']) for f in report['findings'] if f['category']=='tls-configuration-review'],
                configuration_note='Configuration clues are archive-level context only. No link to a particular task or effective deployment is established, so they do not increase priority.')
