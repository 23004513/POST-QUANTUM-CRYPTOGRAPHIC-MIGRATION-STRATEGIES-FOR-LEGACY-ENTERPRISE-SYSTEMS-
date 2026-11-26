const {readFileSync}=require('node:fs');
const {join}=require('node:path');
const vm=require('node:vm');
const test=require('node:test');
const assert=require('node:assert/strict');
function render(report) {
  const nodes={};
  const el=(tag,text)=>({tag,textContent:text||'',children:[],append(...items){this.children.push(...items)},replaceChildren(...items){this.children=items}});
  const context=vm.createContext({el,$:id=>nodes[id]||(nodes[id]=el('div'))});
  const source=readFileSync(join(__dirname,'app.js'),'utf8');
  vm.runInContext(source.slice(source.indexOf('function renderRoadmap('),source.indexOf('function percentage(')),context);
  context.renderRoadmap(report);
  return nodes;
}
const fixture=(id,order,context='application/config; deployment unverified')=>({task_id:id,title:'Signature: SHA256withRSA',algorithms:['SHA256withRSA'],path:`src/${id}.java`,context,purpose:'signature',purpose_confidence:'API evidence',evidence:[{finding_id:`F-${id}`,path:`src/${id}.java`,line:5,snippet:'real source evidence'}],priority:{order,tied:order===1,reason:'Direct endpoint clue',endpoint_clues:[],confirmations_needed:[]},dependencies:[],dependency_evidence:[],components_to_change:['Change the evidenced component'],compatibility_checks:['Check peers'],validation_tests:['Test valid and invalid signatures'],replacement:'Conditional signature migration'});
const report=tasks=>({report_id:'example',migration_roadmap:{version:'1.2',tasks,priority_order:{configuration_clues:[]}}});
function walk(node){return [node,...(node.children||[]).flatMap(walk)];}
const tree=nodes=>Object.values(nodes).flatMap(walk);
const text=node=>[node.textContent,...(node.children||[]).map(text)].join(' ');
const visible=node=>node.tag==='details' ? text(node.children[0]) : [node.textContent,...(node.children||[]).map(visible)].join(' ');

test('older assessments explicitly require rescan',()=>{
  const output=JSON.stringify(render({migration_roadmap:{version:'1.1'}}));
  assert.match(output,/Upload the ZIP again/); assert.doesNotMatch(output,/Sequence wave/);
});
test('every work package appears exactly once with no lost evidence',()=>{
  const tasks=[fixture('M1',1),fixture('M2',1),fixture('M3',2),fixture('M4',3),fixture('M5',null),fixture('M6',1,'test'),fixture('M7',null,'lesson/example')];
  const input=report(tasks), before=JSON.stringify(input), nodes=render(input), cards=tree(nodes).filter(n=>n.tag==='article');
  assert.equal(cards.length,tasks.length);
  for(const task of tasks){
    const matches=cards.filter(n=>n.id===`task-${task.task_id}`); assert.equal(matches.length,1);
    assert.ok(text(matches[0]).includes(`${task.path}:5`));
    assert.equal(matches[0].children.filter(n=>n.tag==='details').length,1);
    assert.ok(text(matches[0]).includes('Testing steps'));
  }
  assert.equal(JSON.stringify(input),before);
  assert.equal(tree(nodes).filter(n=>n.tag==='table').length,0);
});
test('initial card shows only concise fields and hides source and instructions',()=>{
  const card=tree(render(report([fixture('M1',1)]))).find(n=>n.tag==='article');
  const output=visible(card);
  for(const value of ['Priority 1 — tied','SHA256withRSA','M1.java:5','Direct endpoint clue','Conditional signature migration','View details']) assert.ok(output.includes(value),value);
  for(const value of ['real source evidence','Testing steps','QES:','Needs confirmation']) assert.ok(!output.includes(value),value);
});
test('education is collapsed and production comes first; ties and later orders survive',()=>{
  const nodes=render(report([fixture('T1',1,'test'),fixture('P1',1),fixture('P2',1),fixture('P3',3),fixture('E1',null,'lesson/example')]));
  const root=nodes['roadmap-steps'];
  const education=root.children.find(n=>n.tag==='details' && text(n.children[0]).startsWith('Tests and examples'));
  assert.ok(education); assert.ok(!education.open);
  assert.equal(walk(education).filter(n=>n.tag==='article').length,2);
  assert.ok(!visible(root).includes('T1.java'));
  assert.ok(visible(root).includes('Priority 3'));
  assert.equal((visible(root).match(/Priority 1 — tied/g)||[]).length,2);
  assert.ok(root.children.indexOf(education)>root.children.findIndex(n=>n.tag==='section'));
});
test('empty and excluded-only scan produces no invented migration work',()=>{
  const input=report([]); input.findings=[{algorithm:'ML-DSA',category:'pqc-reference'},{algorithm:'HmacSHA256',category:'hash/mac/key-review'}];
  const nodes=render(input);
  assert.equal(tree(nodes).filter(n=>n.tag==='article').length,0);
  assert.ok(text(nodes['roadmap-steps']).includes('No production migration candidates'));
});
