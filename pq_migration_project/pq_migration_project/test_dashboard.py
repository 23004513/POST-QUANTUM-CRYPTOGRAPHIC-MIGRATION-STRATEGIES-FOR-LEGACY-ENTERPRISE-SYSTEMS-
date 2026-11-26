import http.client
import io
import json
from pathlib import Path
import tempfile
import threading
import unittest
import zipfile
from dashboard import DashboardServer, decision

def archive(source='Signature.getInstance("SHA256withRSA");',name='app/Main.java'):
    out=io.BytesIO()
    with zipfile.ZipFile(out,'w') as z: z.writestr(name,source)
    return out.getvalue()

class DashboardTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)
        self.demo=self.root/'demo.zip'; self.demo.write_bytes(archive())
        self.server=DashboardServer(('127.0.0.1',0),self.root/'reports',self.demo)
        self.thread=threading.Thread(target=self.server.serve_forever,daemon=True)
        self.thread.start()
    def tearDown(self):
        self.server.shutdown(); self.server.server_close(); self.thread.join()
        self.temp.cleanup()
    def request(self,path,method='GET',body=None,headers=None):
        connection=http.client.HTTPConnection('127.0.0.1',self.server.server_port,timeout=10)
        connection.request(method,path,body=body,headers=headers or {})
        response=connection.getresponse()
        result=(response.status,response.read(),dict(response.getheaders()))
        connection.close()
        return result
    def upload(self,data=None,name='application.zip'):
        return self.request('/api/scan','POST',archive() if data is None else data,
                            {'X-Scan-Token':self.server.token,'X-File-Name':name})
    def test_home_and_session(self):
        status,body,headers=self.request('/')
        self.assertEqual(status,200); self.assertIn(b'PQ Review',body)
        self.assertEqual(headers['X-Content-Type-Options'],'nosniff')
        self.assertIn("frame-ancestors 'none'",headers['Content-Security-Policy'])
        status,body,_=self.request('/api/session')
        self.assertEqual(json.loads(body)['token'],self.server.token)
    def test_upload_real_evidence_and_download(self):
        status,body,_=self.upload()
        r=json.loads(body)
        self.assertEqual(status,201)
        self.assertEqual(r['decisions'],{'replace':1})
        self.assertFalse(r['application_modified'])
        self.assertIn('ML-DSA',r['findings'][0]['decision']['target'])
        status,body,headers=self.request('/api/reports/'+r['report_id']+'/assessment.json')
        self.assertEqual(status,200); self.assertIn('attachment',headers['Content-Disposition'])
        self.assertEqual(json.loads(body)['sha256'],r['sha256'])
        self.assertFalse(list((self.root/'reports').glob('upload-*')))
        self.assertEqual(r['migration_roadmap']['archive'],'application.zip')
        status,body,_=self.request('/api/reports/'+r['report_id']+'/migration_roadmap.json')
        self.assertEqual(status,200)
        self.assertEqual(json.loads(body),r['migration_roadmap'])
        status,body,_=self.request('/api/reports/'+r['report_id']+'/migration_roadmap.md')
        self.assertEqual(status,200)
        self.assertIn(b'app/Main.java:1',body)
    def test_repeat_upload_history_preserved(self):
        a=json.loads(self.upload()[1]); b=json.loads(self.upload()[1])
        history=json.loads(self.request('/api/reports')[1])
        self.assertEqual(len(history),2)
        self.assertNotEqual(a['report_id'],b['report_id'])
    def test_bad_zip_returns_readable_error_no_history(self):
        status,body,_=self.upload(b'not a zip')
        self.assertEqual(status,400); self.assertIn('error',json.loads(body))
        self.assertEqual(json.loads(self.request('/api/reports')[1]),[])
    def test_binary_only_not_safe(self):
        status,body,_=self.upload(archive('\x00','app/binary.exe'))
        r=json.loads(body)
        self.assertEqual(status,201)
        self.assertEqual(r['readiness'],'No matches detected — this is not a safety check')
        self.assertFalse(r['quantum_safe_certified'])
    def test_token_host_origin_and_limits(self):
        self.assertEqual(self.request('/api/scan','POST',b'x')[0],403)
        self.assertEqual(self.request('/api/session',headers={'Host':'untrusted.example'})[0],403)
        self.assertEqual(self.request('/api/session',headers={'Origin':'https://untrusted.example'})[0],403)
        status,_,_=self.request('/api/scan','POST',b'',{'X-Scan-Token':self.server.token,'Content-Length':str(101*1024*1024)})
        self.assertEqual(status,413)
        self.assertEqual(self.upload(name='file.exe')[0],400)
    def test_demo_and_missing_report(self):
        status,body,_=self.request('/api/demo','POST',b'',{'X-Scan-Token':self.server.token})
        self.assertEqual(status,201); self.assertEqual(json.loads(body)['archive'],'demo.zip')
        self.assertEqual(self.request('/api/reports/'+'0'*32)[0],404)
        self.assertEqual(self.request('/../requirements.txt')[0],404)
    def test_roles_do_not_confuse_kem_with_signatures(self):
        f=dict(category='public-key-review',algorithm='ECDH',api='KeyAgreement')
        self.assertIn('ML-KEM',decision(f)['target'])
        f.update(algorithm='RSA',api='KeyPairGenerator')
        self.assertIn('Confirm',decision(f)['target'])
        f.update(category='pqc-reference',algorithm='ML-KEM')
        self.assertEqual(decision(f)['status'],'verify')
    def test_concurrent_scan_is_rejected(self):
        self.server.scan_lock.acquire()
        try: self.assertEqual(self.upload()[0],409)
        finally: self.server.scan_lock.release()

if __name__=='__main__': unittest.main()
