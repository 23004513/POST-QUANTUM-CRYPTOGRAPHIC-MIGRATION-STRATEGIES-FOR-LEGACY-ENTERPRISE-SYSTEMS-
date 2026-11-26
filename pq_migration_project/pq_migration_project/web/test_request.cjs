// Regression checks for the browser request function, using Node's built-in test runner.
const {readFileSync} = require('node:fs');
const {join} = require('node:path');
const vm = require('node:vm');
const test = require('node:test');
const assert = require('node:assert/strict');

function client(fetch) {
  const source = readFileSync(join(__dirname, 'app.js'), 'utf8');
  const begin = source.indexOf('async function request(');
  const end = source.indexOf('\nasync function history(', begin);
  const context = vm.createContext({fetch, state:{session:{token:'old-token'}}});
  vm.runInContext(source.slice(begin, end), context);
  return context;
}
const response = (data, status=200) => ({ok:status >= 200 && status < 300, status, json:async()=>data});

test('an open page refreshes its expired token before sending the original ZIP once', async()=> {
  const calls = [];
  const body = {name:'chosen.zip'};
  const app = client(async(url, options)=> {
    calls.push({url, options});
    if (url === '/api/session') return response({token:'restarted-token'});
    assert.equal(options.headers['X-Scan-Token'], 'restarted-token');
    assert.equal(options.headers['Content-Type'], 'application/zip');
    assert.equal(options.body, body);
    return response({report_id:'complete'});
  });
  assert.equal((await app.request('/api/scan', {method:'POST',headers:{'X-Scan-Token':'old-token','Content-Type':'application/zip'},body})).report_id, 'complete');
  assert.deepEqual(calls.map(x=>x.url), ['/api/session','/api/scan']);
});

test('refresh failure prevents uploading and explains how to reconnect', async()=> {
  const urls = [];
  const app = client(async url=> {urls.push(url); throw new TypeError('Failed to fetch');});
  await assert.rejects(app.request('/api/scan', {method:'POST',body:{}}), /Keep dashboard.py running/);
  assert.deepEqual(urls, ['/api/session']);
});

test('a dropped upload is not automatically replayed', async()=> {
  let uploads = 0;
  const app = client(async url=> {
    if (url === '/api/session') return response({token:'current'});
    uploads++; throw new TypeError('Failed to fetch');
  });
  await assert.rejects(app.request('/api/scan', {method:'POST',body:{}}), /selected file is still available/);
  assert.equal(uploads, 1);
});

test('server validation messages are preserved', async()=> {
  const app = client(async url=>url === '/api/session' ? response({token:'current'}) : response({error:'Choose an application source .zip file.'},400));
  await assert.rejects(app.request('/api/scan',{method:'POST'}), /Choose an application source/);
});
