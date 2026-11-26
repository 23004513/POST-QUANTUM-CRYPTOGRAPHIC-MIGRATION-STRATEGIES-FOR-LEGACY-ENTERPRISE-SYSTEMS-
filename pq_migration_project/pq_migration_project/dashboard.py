"""Local application assessment dashboard. Run: python dashboard.py --port 8765."""
import argparse
from collections import Counter
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import re
import secrets
import socket
import tempfile
import threading
from urllib.parse import unquote, urlsplit
import uuid
import zipfile

from scan_application import MAX_ARCHIVE, scan_archive, write_reports

ROOT = Path(__file__).resolve().parents[1]
WEB = Path(__file__).parent / 'web'
EXPORTS = {'assessment.json':'application/json', 'assessment.md':'text/markdown; charset=utf-8',
           'review_inventory.csv':'text/csv; charset=utf-8',
           'migration_roadmap.json':'application/json', 'migration_roadmap.md':'text/markdown; charset=utf-8'}

def decision(finding):
    category, alg, api = finding['category'], finding['algorithm'].upper(), finding['api']
    if category == 'public-key-review':
        if api == 'Signature' or any(x in alg for x in ('ECDSA','ED25519','ED448','WITHRSA','WITHDSA')):
            target = 'ML-DSA / SLH-DSA signatures'
        elif api == 'KeyAgreement' or alg in ('ECDH','DH','DIFFIEHELLMAN','X25519','X448','XDH'):
            target = 'Supported ML-KEM-based key establishment'
        elif api == 'Cipher' and 'RSA' in alg:
            target = 'Redesign: ML-KEM key establishment + authenticated data encryption'
        else:
            target = 'Confirm signing vs key-establishment role first'
        return dict(status='replace', label='PQ replacement candidate', target=target,
                    explanation='Plan migration if this classical algorithm is used in the deployed system. Confirm protocol and provider support; this is not a drop-in code replacement.')
    if category == 'classical-crypto-review':
        return dict(status='modernize',label='Modernize existing cryptography',
                    target='Purpose-appropriate modern hash or authenticated encryption',
                    explanation='This is a classical security review, separate from PQ migration. Confirm how the primitive is used before choosing its replacement.')
    if category == 'pqc-reference':
        return dict(status='verify',label='PQC reference — verify use',target='Verify provider, parameters and interoperability',
                    explanation='A PQC name in source is not proof of an active, correctly configured post-quantum implementation.')
    if category == 'unresolved':
        return dict(status='unresolved',label='Algorithm not visible here',target='Check which method the program chooses when it runs',
                    explanation='The code chooses the algorithm indirectly. The source pattern does not reveal the actual algorithm, provider or configuration selected at runtime.')
    if category in ('symmetric-review','hash/mac/key-review','password-storage-review'):
        return dict(status='review',label='Review parameters and purpose',target='No automatic PQ substitution',
                    explanation='These primitives have a different role from public-key cryptography. Check key strength, modes, KDF parameters and key management; this is not a safe/unsafe certification.')
    return dict(status='review',label='More evidence needed',target='Resolve runtime algorithm or deployment configuration',
                explanation='Source evidence does not establish the effective algorithm or protocol. Inspect the deployment before making a replacement decision.')

def enrich(report, report_id):
    for f in report['findings']:
        f['decision'] = decision(f)
        api = f['api']
        alg = f['algorithm']
        d = f['decision']
        if d['status']=='replace':
            if 'ML-DSA' in d['target']:
                d['plain_target']='Plan to move this signing job to a quantum-resistant signature method, such as ML-DSA.'
            elif 'ML-KEM' in d['target']:
                d['plain_target']='Plan to change how the computers agree on their shared connection key, using a supported quantum-resistant method such as ML-KEM.'
            elif d['target'].startswith('Redesign'):
                d['plain_target']='Ask an engineer what the public key is used for, then update the key setup and keep secure data encryption as a separate step.'
            else:
                d['plain_target']='Ask whether this code checks who sent a message or helps computers agree on a shared secret. The answer determines the replacement.'
        elif d['status']=='modernize':
            d['plain_target']='This older method needs a normal security review. Choose its replacement based on why the code uses it.'
        elif d['status']=='verify':
            d['plain_target']='The code mentions a newer method. Confirm the app really uses it and that the other end of the connection supports it.'
        else:
            d['plain_target']='Ask a developer what this setting or method does in the running application.'
        if alg == '<dynamic>':
            f['plain_name']='Algorithm chosen by the program'
            f['plain_meaning']='The program chooses this method while running. The source scan cannot tell which one it picks.'
        elif 'ECDSA' in alg.upper() or 'WITHRSA' in alg.upper() or (api=='Signature' and 'EC' in alg.upper()):
            f['plain_name']='Digital signature method'
            f['plain_meaning']='A digital signature helps check who created a message and whether it changed. This is a public-key feature that could need a quantum-resistant signature method.'
        elif 'ECDH' in alg.upper() or alg.upper() in ('DH','DIFFIEHELLMAN','X25519','X448','XDH'):
            f['plain_name']='A way for two computers to agree on a secret key'
            f['plain_meaning']='This is used to set up a shared key for a secure connection. A quantum-resistant key-agreement method could replace the key setup; the data-encryption step is separate.'
        elif 'RSA' in alg.upper():
            f['plain_name']='RSA public-key method'
            f['plain_meaning']='RSA is an older public-key method. It may be used for signatures or to set up encryption, so check its job in this part of the code before choosing a replacement.'
        elif alg.upper() in ('EC','ED25519','ED448'):
            f['plain_name']='Digital signature or public-key method'
            f['plain_meaning']='This kind of public-key method may be used for signatures. The match alone does not prove what job it performs in the running app.'
        elif alg.upper()=='MD5':
            f['plain_name']='MD5 message fingerprint'
            f['plain_meaning']='A short fingerprint used to compare data. MD5 is considered outdated for security checks. This is a normal security issue, separate from quantum migration.'
        elif alg.lower().startswith('hmac'):
            f['plain_name']='Secret-key message check'
            f['plain_meaning']='This uses a shared secret to check whether a message came from someone who knows that secret and whether the message changed. It does a different job from quantum-resistant key setup or signatures.'
        elif 'SHA' in alg.upper() and 'WITH' not in alg.upper():
            f['plain_name']=f'{alg} message fingerprint or check'
            f['plain_meaning']='A hash creates a short check value for data. Whether this use is safe depends on its purpose; password storage needs a password-specific method.'
        elif alg.lower().startswith(('argon','bcrypt','scrypt','pbkdf')):
            f['plain_name']='Password-protection method'
            f['plain_meaning']='This deliberately slows guesses at a password. Check its settings; post-quantum key exchange does not replace password storage.'
        elif alg.lower().startswith('sha256with'):
            f['plain_name']='Keyed message check or digital signature'
            f['plain_meaning']='This method helps verify that a message came from the expected source and was not altered. Check which type of key it uses before assessing quantum risk.'
        elif 'TLS' in alg.upper():
            f['plain_name']='Secure-connection setting in the source files'
            f['plain_meaning']='This is a default written in a settings file. The live app may override it or use a separate server, so inspect the actual running setup.'
        else:
            f['plain_name']=f'{alg} cryptography reference'
            f['plain_meaning']='The scanner found this name in a crypto-related call. The file and surrounding code determine what it is doing.'
    counts = Counter(f['decision']['status'] for f in report['findings'])
    report.update(report_id=report_id, created_at=datetime.now(timezone.utc).isoformat(),
                  decisions=dict(counts), application_modified=False,
                  encryption_status='Not performed — assessment only',
                  readiness='Possible changes found — check where they are used' if counts['replace'] else
                            ('A person should review these matches' if report['findings'] else 'No matches detected — this is not a safety check'))
    return report

def summary(r):
    return {k:r[k] for k in ('report_id','archive','created_at','readiness','files_scanned','decisions')}

class DashboardServer(ThreadingHTTPServer):
    daemon_threads = True
    def __init__(self, address, data_dir, demo_path=None):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True,exist_ok=True)
        self.demo_path = Path(demo_path) if demo_path else ROOT/'inputs/WebGoat-main.zip'
        if demo_path is None and not self.demo_path.is_file():
            self.demo_path = ROOT.parent/'WebGoat-main.zip'
        self.token = secrets.token_urlsafe(32)
        self.scan_lock = threading.Lock()
        super().__init__(address, Handler)

    def assess(self, path, name):
        report_id=uuid.uuid4().hex
        r=scan_archive(path)
        r['archive']=name
        r=enrich(r,report_id)
        return self.save_report(r)

    def save_report(self, r):
        report_id=r['report_id']
        folder=self.data_dir/report_id
        write_reports(r,folder)
        with (folder/'assessment.md').open('a',encoding='utf-8') as f:
            f.write('\n## Replacement decisions\n\nApplication modified/encrypted: **No — assessment only**.\n\n')
            for item in r['findings']:
                d=item['decision']
                f.write(f"- {item['finding_id']}: **{d['label']}**. {d['target']}. {d['explanation']}\n")
        # History becomes visible only after every report has been written.
        (folder/'complete').touch()
        return r

class Handler(BaseHTTPRequestHandler):
    server_version='PQReview/1.0'
    def setup(self):
        super().setup()
        self.connection.settimeout(60)

    def reply(self, status, data, mime='application/json', download=None):
        if isinstance(data,(dict,list)): data=json.dumps(data).encode('utf-8')
        elif isinstance(data,str): data=data.encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type',mime)
        self.send_header('Content-Length',str(len(data)))
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('X-Frame-Options','DENY')
        self.send_header('Referrer-Policy','no-referrer')
        self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; connect-src 'self'; object-src 'none'; frame-ancestors 'none'; base-uri 'none'")
        if download: self.send_header('Content-Disposition',f'attachment; filename="{download}"')
        self.end_headers()
        self.wfile.write(data)

    def local_request(self):
        port=self.server.server_port
        hosts={f'127.0.0.1:{port}',f'localhost:{port}'}
        if self.headers.get('Host') not in hosts:
            self.reply(403,{'error':'Use the local dashboard address.'}); return False
        origin=self.headers.get('Origin')
        if origin and origin not in {f'http://{h}' for h in hosts}:
            self.reply(403,{'error':'Cross-origin requests are not allowed.'}); return False
        return True

    def report_folder(self, report_id):
        if not re.fullmatch(r'[a-f0-9]{32}',report_id): return None
        folder=self.server.data_dir/report_id
        return folder if (folder/'complete').is_file() else None

    def do_GET(self):
        if not self.local_request(): return
        path=urlsplit(self.path).path
        if path=='/api/session':
            return self.reply(200,dict(token=self.server.token,max_bytes=MAX_ARCHIVE,
                                       demo_available=self.server.demo_path.is_file()))
        if path=='/api/reports':
            reports=[]
            for folder in self.server.data_dir.iterdir():
                if not self.report_folder(folder.name): continue
                try: reports.append(summary(json.loads((folder/'assessment.json').read_text(encoding='utf-8'))))
                except (ValueError,OSError,KeyError): continue
            return self.reply(200,sorted(reports,key=lambda r:r['created_at'],reverse=True))
        match=re.fullmatch(r'/api/reports/([a-f0-9]{32})(?:/([a-z_.]+))?',path)
        if match:
            folder=self.report_folder(match[1])
            name=match[2] or 'assessment.json'
            if folder and name in EXPORTS and (folder/name).is_file():
                return self.reply(200,(folder/name).read_bytes(),EXPORTS[name],name if match[2] else None)
        static={'/':'index.html','/app.js':'app.js','/style.css':'style.css','/favicon.svg':'favicon.svg'}
        if path in static:
            mime={'/':'text/html; charset=utf-8','/app.js':'text/javascript; charset=utf-8',
                  '/style.css':'text/css; charset=utf-8','/favicon.svg':'image/svg+xml'}[path]
            return self.reply(200,(WEB/static[path]).read_bytes(),mime)
        self.reply(404,{'error':'Not found'})

    def do_POST(self):
        if not self.local_request(): return
        if not secrets.compare_digest(self.headers.get('X-Scan-Token',''),self.server.token):
            return self.reply(403,{'error':'Your dashboard session expired. Reload the page and try again.',
                                   'code':'SESSION_EXPIRED'})
        path=urlsplit(self.path).path
        if path not in ('/api/scan','/api/demo'): return self.reply(404,{'error':'Not found'})
        if not self.server.scan_lock.acquire(blocking=False):
            return self.reply(409,{'error':'Another scan is running. Try again when it finishes.'})
        try:
            if path=='/api/demo':
                if not self.server.demo_path.is_file(): return self.reply(404,{'error':'WebGoat example ZIP is not available.'})
                report=self.server.assess(self.server.demo_path,self.server.demo_path.name)
            else:
                if self.headers.get('Transfer-Encoding'): return self.reply(400,{'error':'Use a fixed-length ZIP upload.'})
                try: length=int(self.headers.get('Content-Length','0'))
                except ValueError: return self.reply(400,{'error':'Invalid upload length.'})
                if not 0<length<=MAX_ARCHIVE: return self.reply(413,{'error':'Choose a nonempty ZIP no larger than 100 MiB.'})
                name=unquote(self.headers.get('X-File-Name','application.zip')).replace('\\','/').split('/')[-1]
                if not name.lower().endswith('.zip') or len(name)>200 or any(ord(c)<32 for c in name):
                    return self.reply(400,{'error':'Choose an application source .zip file.'})
                with tempfile.TemporaryDirectory(prefix='upload-',dir=self.server.data_dir) as temp:
                    archive=Path(temp)/'application.zip'
                    with archive.open('wb') as f:
                        remaining=length
                        while remaining:
                            chunk=self.rfile.read(min(1024*1024,remaining))
                            if not chunk: raise ValueError('Upload was interrupted; try again.')
                            f.write(chunk); remaining-=len(chunk)
                    report=self.server.assess(archive,name)
            self.reply(201,report)
        except (ValueError,zipfile.BadZipFile,RuntimeError,NotImplementedError) as e:
            self.reply(400,{'error':str(e)})
        except (socket.timeout,TimeoutError):
            self.reply(408,{'error':'Upload timed out. Try again.'})
        except OSError:
            self.reply(500,{'error':'Unable to read the archive or save the report. Check disk space and permissions.'})
        finally:
            self.server.scan_lock.release()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port',type=int,default=8765)
    args=parser.parse_args()
    if not 1<=args.port<=65535: parser.error('Port must be between 1 and 65535')
    try: server=DashboardServer(('127.0.0.1',args.port),ROOT/'reports/dashboard')
    except OSError as e: parser.error(f'Cannot start the dashboard: {e}. Try --port 8766.')
    print(f'PQ Review is running at http://127.0.0.1:{args.port}',flush=True)
    print('Local-only. Press Ctrl+C to stop. Uploaded archives are discarded after assessment.',flush=True)
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()

if __name__=='__main__': main()
