'use strict';
const $ = id => document.getElementById(id);
const state = {session: null, file: null, busy: false, report: null, history: [], loading: 0};
const el = (tag, text, cls) => {const n = document.createElement(tag); if (text != null) n.textContent = text; if (cls) n.className = cls; return n;};
const date = value => new Date(value).toLocaleString(undefined, {month:'short',day:'numeric',hour:'2-digit',minute:'2-digit'});
function announce(message) {$('live-status').textContent = message;}
function error(message) {$('error').textContent = message || ''; $('error').hidden = !message; if (message) announce(message);}
function setBusy(value) {
  state.busy = value;
  $('archive').disabled = value;
  $('analyze').disabled = value || !state.file || !state.session;
  $('demo').disabled = value || !state.session?.demo_available;
  $('progress').hidden = !value;
  $('refresh').disabled = value;
  document.querySelectorAll('.history-item').forEach(n => n.disabled = value);
}
function choose(file) {
  if (state.busy) return;
  error('');
  state.file = null;
  if (!file) return;
  if (!file.name.toLowerCase().endsWith('.zip')) {error('Please choose an application source ZIP. Other file types are not supported.');}
  else if (!file.size || file.size > 100 * 1024 * 1024) {error('Choose a nonempty ZIP no larger than 100 MiB.');}
  else {state.file = file;}
  $('file-title').textContent = state.file ? file.name : 'Drop your application ZIP here';
  $('file-subtitle').textContent = state.file ? `${(file.size / (1024 * 1024)).toFixed(2)} MiB · ready to analyze` : 'or click to browse files';
  setBusy(false);
}
async function request(url, options = {}) {
  const mutating = (options.method || 'GET').toUpperCase() === 'POST';
  if (mutating) {
    // A dashboard restart rotates the token while existing browser pages stay open.
    // Refresh before sending a potentially large ZIP, preserving the selected input.
    state.session = await request('/api/session');
    options = {...options, headers:{...options.headers, 'X-Scan-Token':state.session.token}};
  }
  let response;
  try {response = await fetch(url, options);}
  catch {throw new Error('Cannot reach the local dashboard. Keep dashboard.py running at this address, then try again. Your selected file is still available.');}
  let data;
  try {data = await response.json();} catch {throw new Error('The local server returned an unreadable response. Check its terminal.');}
  if (!response.ok) throw new Error(data.error || `Request failed (${response.status}).`);
  return data;
}
async function history() {
  state.history = await request('/api/reports');
  renderHistory();
}
function renderHistory() {
  const root = $('history'); root.replaceChildren();
  if (!state.history.length) {root.append(el('p','No scans yet. Your assessments will appear here.')); return;}
  for (const item of state.history) {
    const button = el('button',null,'history-item' + (state.report?.report_id === item.report_id ? ' selected' : ''));
    button.append(el('strong',item.archive),el('small',date(item.created_at)));
    button.title = item.archive;
    button.disabled = state.busy;
    button.addEventListener('click',() => loadReport(item.report_id));
    root.append(button);
  }
}
async function loadReport(id) {
  const sequence = ++state.loading;
  try {const report = await request(`/api/reports/${id}`); if (sequence !== state.loading) return; showReport(report); error('');}
  catch (e) {error(e.message);}
}
async function analyze(demo = false) {
  if (state.busy || !state.session || (!demo && !state.file)) return;
  error(''); setBusy(true); ++state.loading;
  $('progress-text').textContent = demo ? 'Reading WebGoat’s code and looking for security methods…' : 'Reading your app’s code and looking for security methods…';
  announce('Assessment in progress.');
  try {
    const headers = {'X-Scan-Token':state.session.token};
    const options = {method:'POST',headers};
    if (!demo) {headers['Content-Type'] = 'application/zip'; headers['X-File-Name'] = encodeURIComponent(state.file.name); options.body = state.file;}
    const report = await request(demo ? '/api/demo' : '/api/scan',options);
    showReport(report);
    await history();
    announce(`Assessment complete. ${report.findings.length} source findings. No application changes made.`);
    $('results').scrollIntoView({behavior:'smooth',block:'start'});
  } catch(e) {error(e.message || 'Cannot connect to the local server. Check that dashboard.py is running.');}
  finally {setBusy(false);}
}
function showReport(r) {
  state.report = r;
  $('empty').hidden = true; $('results').hidden = false;
  $('report-name').textContent = r.archive;
  $('report-date').textContent = `Checked ${date(r.created_at)} · saved on this computer`;
  $('training-note').hidden = !r.training_application;
  $('metric-files').textContent = r.files_scanned.toLocaleString();
  $('metric-coverage').textContent = r.java_files_scanned ? `${r.java_files_scanned} Java files, plus selected settings` : 'No Java source files were read';
  const replacementCount = r.findings.filter(f => findingStatus(f) === 'replace').length;
  $('metric-replace').textContent = percentage(replacementCount,r.findings.length);
  const productionMatches = r.findings.filter(f => f.decision.status==='replace' && f.context.startsWith('application')).length;
  const appReviewMatches = r.findings.filter(f => f.decision.status!=='replace' && f.context.startsWith('application')).length;
  const lessonMatches = r.findings.filter(f => f.decision.status==='replace' && f.context==='lesson/example').length;
  const testMatches = r.findings.filter(f => f.decision.status==='replace' && f.context==='test').length;
  $('metric-replace-help').textContent = r.decisions.replace ? `${productionMatches} app/config · ${lessonMatches} lessons · ${testMatches} tests` : 'No matches in scanned files; this does not mean no risk';
  const otherCategories = new Set(['classical-crypto-review','symmetric-review','password-storage-review','hash/mac/key-review','tls-configuration-review']);
  const otherMethods = r.findings.filter(f => otherCategories.has(f.category)).length;
  const unresolved = r.findings.filter(f => f.category === 'unresolved' || f.category === 'pqc-reference').length;
  $('metric-modernize').textContent = percentage(otherMethods,r.findings.length);
  $('metric-modernize-help').textContent = otherMethods ? 'Passwords, hashes, encryption, or settings to inspect' : 'No such matches in scanned files';
  $('metric-review').textContent = percentage(unresolved,r.findings.length);
  $('metric-review-help').textContent = unresolved ? 'The exact method needs runtime or provider details' : 'No such matches in scanned files';
  for (const [id,count] of [['metric-replace-help',replacementCount],['metric-modernize-help',otherMethods],['metric-review-help',unresolved]]) {
    $(id).textContent = `${count} of ${r.findings.length} findings. ` + $(id).textContent;
  }
  if (productionMatches) {
    $('readiness').textContent = 'I found older methods in app or settings files.';
    $('readiness-note').textContent = `${productionMatches} possible change${productionMatches===1?'':'s'} appear outside lesson and test folders. Ask a developer to check these files first. This does not yet prove they run in the live app.`;
  } else if (lessonMatches || testMatches) {
    $('readiness').textContent = 'I found older methods in lessons or tests.';
    $('readiness-note').textContent = `Among the ${lessonMatches+testMatches} possible future updates, ${lessonMatches} are in teaching examples${testMatches?` and ${testMatches} in tests`:''}; none are in app/settings files. ${appReviewMatches?`There ${appReviewMatches===1?'is':'are'} also ${appReviewMatches} separate app/settings match${appReviewMatches===1?'':'es'} to check.`:''} For WebGoat, the lesson and test matches likely support the training examples. This scan does not show that those methods are used by the running app.`;
  } else if (r.findings.length) {
    $('readiness').textContent = 'No direct public-key update candidate found in the files I read.';
    $('readiness-note').textContent = `I found ${otherMethods} other security-method match${otherMethods===1?'':'es'} and ${unresolved} method name${unresolved===1?'':'s'} that need runtime details. These may matter for ordinary security, but they are not proof the app can be cracked by a quantum computer. Libraries, live settings, and services outside this ZIP remain unchecked.`;
  } else {
    $('readiness').textContent = r.files_scanned ? 'No recognized patterns in the files I could read.' : 'I could not read supported source files.';
    $('readiness-note').textContent = r.files_scanned ? `I read ${r.files_scanned} supported source/config files but found no patterns this checker recognizes. The app may use cryptography inside libraries, cloud services, other languages, or runtime settings this scan cannot see. Zero matches is not evidence that the app is safe; future quantum crackability remains unknown.` : 'This ZIP did not contain supported source/config files for this checker. It cannot assess the app from this archive. Try a source-code ZIP with Java files; zero scanned files is not a safety result.';
  }
  $('finding-count').textContent = r.findings.length;
  $('search').value = ''; $('decision-filter').value = 'all'; $('context-filter').value = 'all';
  $('coverage-summary').textContent = `I could read ${r.files_scanned} code and settings files. I skipped ${r.skipped_files.length} other files (often images, compiled libraries, or files this first version does not read).`;
  $('archive-hash').textContent = `Archive SHA-256: ${r.sha256}`;
  $('limitations').replaceChildren(...r.limitations.map(t => el('li',t)));
  for (const [id,name] of [['export-md','assessment.md'],['export-json','assessment.json'],['export-csv','review_inventory.csv']]) {$(id).href = `/api/reports/${r.report_id}/${name}`;}
  renderRoadmap(r); renderFindings(); renderHistory();
}
function findingStatus(f) { return f.category === 'unresolved' ? 'unresolved' : f.decision.status; }
function renderRoadmap(report) {
  const roadmap = report.migration_roadmap, root = $('roadmap-steps');
  root.replaceChildren();
  if (!roadmap || roadmap.version !== '1.2') {
    $('roadmap-summary').textContent = 'Upload the ZIP again to generate the current priority summary. Existing findings and downloads remain available.';
    return;
  }
  const tasks = roadmap.tasks;
  $('roadmap-summary').textContent = `${tasks.length} work packages. Source-based priorities are provisional; equal priorities are tied. Application paths do not confirm production deployment. Tests and examples have a separate review order.`;
  const exports = el('div',null,'exports');
  for (const [label,file] of [['Download roadmap','migration_roadmap.md'],['Roadmap JSON','migration_roadmap.json']]) {
    const a=el('a',label,'button secondary'); a.href=`/api/reports/${report.report_id}/${file}`; a.download=''; exports.append(a);
  }
  root.append(exports);
  const educational = task => ['test','lesson/example'].includes(task.context);
  const sorted = items => [...items].sort((a,b)=>(a.priority?.order ?? Infinity)-(b.priority?.order ?? Infinity));
  function item(task) {
    const p=task.priority || {}, card=el('article',null,'roadmap-task'); card.id=`task-${task.task_id}`;
    const order=p.order == null ? 'Unresolved — Needs manual verification' : `Priority ${p.order}${p.tied ? ' — tied' : ''}`;
    card.append(el('span',order,'roadmap-status'),el('h4',(task.algorithms || [task.title]).join(', ')));
    const locations=[...new Set(task.evidence.map(e=>`${e.path.split('/').pop()}:${e.line}`))];
    const location=el('p',locations.join('; '),'roadmap-path'); location.title=task.path; card.append(location);
    // Keep the task-specific reason, with shared limitations explained once above.
    const reason=(p.reason || 'The source does not establish an order.')
      .replace(' No directly associated endpoint annotation was detected; this is not evidence of no exposure.','')
      .replace(' Direct endpoint-method annotation provides a source-level exposure clue; it does not establish internet exposure.',' Direct endpoint-method annotation detected.')
      .replace(' Confirm this local source flow at runtime.','');
    card.append(el('p',reason),el('p',(task.replacement || '').replace(/^Needs confirmation — /,'Next step: '),'roadmap-strategy'));
    const details=el('details',null,'task-details'); details.append(el('summary','View details'));
    details.append(el('p',`${task.task_id} · ${task.context} · Purpose: ${task.purpose}. Confidence: ${task.purpose_confidence || p.confidence}.`));
    details.append(el('h5','Source evidence'));
    for (const e of task.evidence) {
      details.append(el('p',`${e.finding_id || ''} · ${e.path}:${e.line} · ${e.api || ''}${e.enclosing_method ? ` · ${e.enclosing_method}` : ''}`,'roadmap-path'));
      if(e.snippet) {const pre=el('pre'); pre.append(el('code',e.snippet)); details.append(pre);}
    }
    for (const clue of p.endpoint_clues || []) details.append(el('p',`${clue.path}:${clue.line} · @${clue.annotation}`,'roadmap-path'));
    for (const [heading,field] of [['Implementation instructions','components_to_change'],['Compatibility checks','compatibility_checks'],['Testing steps','validation_tests']]) {
      const list=el('ul'); list.append(...(task[field] || []).map(text=>el('li',text))); details.append(el('h5',heading),list);
    }
    details.append(el('h5','Dependencies'));
    if (!(task.dependencies || []).length) details.append(el('p','No prerequisite established by this scan. Verify runtime dependencies.'));
    for (const id of task.dependencies || []) {const link=el('a',id+' ','text-link'); link.href=`#task-${id}`; details.append(link);}
    for (const link of task.dependency_evidence || []) details.append(el('p',link.evidence));
    const checklist=['Verify deployed use and ownership.','Confirm provider, runtime dependencies and peer compatibility.'];
    if(p.order == null || task.purpose==='key lifecycle') checklist.push('Resolve the algorithm and its signing or key-establishment purpose.');
    if((p.endpoint_clues || []).length) checklist.push('Verify endpoint reachability and authentication; an annotation does not establish internet exposure.');
    if(educational(task)) checklist.push('Confirm the teaching or fixture objective before changing this code.');
    const checks=el('ul'); checks.append(...checklist.map(text=>el('li',text))); details.append(el('h5','Confirm before acting'),checks);
    card.append(details); return card;
  }
  function group(label,items,parent) {
    const section=el('section',null,'roadmap-scope'); section.append(el('h3',`${label} (${items.length})`));
    if (!items.length) section.append(el('p','No work packages in this group.','fineprint'));
    for(const task of sorted(items)) section.append(item(task));
    parent.append(section);
  }
  const production=tasks.filter(t=>!educational(t));
  if(!production.length) root.append(el('p','No production migration candidates identified in this scan.'));
  group('Priority 1 — Review first',production.filter(t=>t.priority?.order===1),root);
  group('Priority 2 — Investigate next',production.filter(t=>t.priority?.order>1),root);
  // The second section collects later work; each card retains its exact original
  // order (including 3+) rather than inventing or flattening priority tiers.
  group('Unresolved — Needs manual verification',production.filter(t=>t.priority?.order==null),root);
  const teaching=el('details',null,'roadmap-education');
  const teachingTasks=tasks.filter(educational);
  teaching.append(el('summary',`Tests and examples — Separate review (${teachingTasks.length})`));
  teaching.append(el('p','These tasks support tests or teaching examples, not confirmed production vulnerabilities. Original review priorities and ties are preserved.'));
  group('Examples',teachingTasks.filter(t=>t.context==='lesson/example'),teaching);
  group('Tests',teachingTasks.filter(t=>t.context==='test'),teaching); root.append(teaching);
  const method=el('details',null,'roadmap-method'); method.append(el('summary','Priority method and optional QES'));
  method.append(el('p',roadmap.priority_order?.method || roadmap.ordering));
  method.append(el('p','Priority 2 — Investigate next collects subsequent work; items retain their original priority numbers, including Priority 3 or later.'));
  method.append(el('p','QES is optional and separate: use the existing Review CSV and inventory planner for priorities and scheduling based on verified business inputs. No QES or dates are inferred here.'));
  if(roadmap.priority_order) {
    method.append(el('p',roadmap.priority_order.configuration_note));
    for(const c of roadmap.priority_order.configuration_clues || []) method.append(el('p',`${c.path}:${c.line} · ${c.algorithm}`,'roadmap-path'));
  }
  root.append(method);
}
function percentage(count,total) { return total ? `${(100 * count / total).toFixed(1)}%` : 'N/A'; }
function actionShare(f,findings) {
  const status = findingStatus(f);
  const count = findings.filter(item => findingStatus(item) === status).length;
  const labels = {replace:'Future update candidates',modernize:'Older-method reviews',review:'Parameter / purpose reviews',unresolved:'Runtime checks',verify:'PQC verification'};
  return `${percentage(count,findings.length)} of findings · ${labels[status] || f.decision.label}`;
}
function renderFindings() {
  if (!state.report) return;
  const query = $('search').value.toLowerCase().trim(), status = $('decision-filter').value, scope = $('context-filter').value;
  const findings = state.report.findings.filter(f => (status === 'all' || findingStatus(f) === status) && (scope === 'all' || (scope === 'application' ? f.context.startsWith('application') : f.context === scope)) && (!query || [f.algorithm,f.path,f.decision.target,f.api].some(v => v.toLowerCase().includes(query))));
  const body = $('finding-rows'); body.replaceChildren();
  for (const f of findings) {
    const row = el('tr'), name = el('td');
    name.append(el('span',f.plain_name || f.algorithm,'algo-name'),el('span',`${f.algorithm} · ${f.path.split('/').pop()}:${f.line}`,'source-file'));
    const effectiveStatus = findingStatus(f);
    const statusCell = el('td');
    const badge = el('span',actionShare(f,state.report.findings),`badge ${effectiveStatus}`);
    badge.title = 'Share of all detected findings assigned this action. This is not a probability, severity or migration-completion score. Filters do not change the denominator.';
    statusCell.append(badge);
    const context = f.context.startsWith('application') ? 'App / settings' : f.context === 'test' ? 'Test' : 'Lesson example';
    const action = el('td'), button = el('button','What does this mean?','row-view');
    button.setAttribute('aria-label',`View ${f.finding_id} ${f.algorithm}`); button.addEventListener('click',()=>detail(f)); action.append(button);
    const target = f.category === 'unresolved' ? 'Check which method the program selects when it runs' : f.decision.plain_target || f.decision.target;
    row.append(name,statusCell,el('td',target),el('td',context),action); body.append(row);
  }
  $('no-findings').hidden = !!findings.length;
  $('table-count').textContent = `Showing ${findings.length} of ${state.report.findings.length} findings`;
}
function detail(f) {
  $('detail-title').textContent = f.plain_name || f.algorithm;
  const status = findingStatus(f);
  $('detail-badge').textContent = actionShare(f,state.report.findings);
  $('detail-badge').className = `badge ${status}`;
  $('detail-plain').textContent = f.plain_meaning || f.decision.explanation;
  const fields = $('detail-fields'); fields.replaceChildren();
  const location=f.context.startsWith('application')?'App or settings file':f.context==='test'?'Test code':'Teaching example';
  const apiNames={Signature:'Digital signature (proves who sent a message)',KeyAgreement:'Shared-key setup (computers agree a secret)',KeyPairGenerator:'Creates a matching public and private key',KeyFactory:'Reads or creates a public key',MessageDigest:'Makes a data fingerprint (hash)',Cipher:'Encrypts or decrypts data',Mac:'Makes a secret-key message check',PasswordEncoder:'Protects stored passwords',Custom:'Hand-written cryptography'};
  for (const [label,value] of [['Found at',`${f.path}:${f.line}`],['Kind of code',apiNames[f.api] || 'Cryptography setting'],['Technical name',f.algorithm],['Part of ZIP',location]]) fields.append(el('dt',label),el('dd',value));
  $('detail-target').textContent = f.category === 'unresolved' ? 'Ask a developer which algorithm and provider the running app selects.' : f.decision.plain_target || f.decision.target;
  $('detail-explanation').textContent = f.decision.explanation;
  $('detail-recommendation').textContent = `The scanner noticed: ${f.recommendation}`;
  $('detail').showModal();
}
$('archive').addEventListener('change',e=>choose(e.target.files[0]));
$('dropzone').addEventListener('dragover',e=>{e.preventDefault(); if (!state.busy) $('dropzone').classList.add('dragging');});
$('dropzone').addEventListener('dragleave',()=> $('dropzone').classList.remove('dragging'));
$('dropzone').addEventListener('drop',e=>{e.preventDefault(); $('dropzone').classList.remove('dragging'); if (e.dataTransfer.files.length !== 1) return error('Choose one application ZIP at a time.'); choose(e.dataTransfer.files[0]);});
$('analyze').addEventListener('click',()=>analyze()); $('demo').addEventListener('click',()=>analyze(true));
$('search').addEventListener('input',renderFindings); $('decision-filter').addEventListener('change',renderFindings); $('context-filter').addEventListener('change',renderFindings);
$('close-detail').addEventListener('click',()=> $('detail').close());
$('detail').addEventListener('click',e=>{if(e.target===$('detail')) {const r=$('detail').getBoundingClientRect(); if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom) $('detail').close();}});
$('refresh').addEventListener('click',()=>history().catch(e=>error(e.message)));
(async()=>{try {state.session=await request('/api/session'); setBusy(false); await history(); if(state.history.length) await loadReport(state.history[0].report_id);} catch(e) {error(`Cannot load the dashboard: ${e.message}`);}})();
