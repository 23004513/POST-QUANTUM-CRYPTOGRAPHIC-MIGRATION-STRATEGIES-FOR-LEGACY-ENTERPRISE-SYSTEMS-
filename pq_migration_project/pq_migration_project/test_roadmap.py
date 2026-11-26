import hashlib
import json
from pathlib import Path
import tempfile
import unittest
import zipfile

from scan_application import scan_archive, write_reports


FLOW = '''public class Signing {
 public void sign() {
  KeyPairGenerator generator = KeyPairGenerator.getInstance("RSA");
  KeyPair pair = generator.generateKeyPair();
  Signature signer = Signature.getInstance("SHA256withRSA");
  signer.initSign(pair.getPrivate());
 }
}'''


class RoadmapTests(unittest.TestCase):
    def scan(self, files):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)/'application.zip'
            with zipfile.ZipFile(path,'w') as archive:
                for name, text in files.items(): archive.writestr(name,text)
            before = hashlib.sha256(path.read_bytes()).hexdigest()
            report = scan_archive(path)
            self.assertEqual(before,hashlib.sha256(path.read_bytes()).hexdigest())
            return report

    def test_every_task_location_algorithm_and_snippet_comes_from_findings(self):
        files={'src/main/Signing.java':FLOW,'src/examples/Example.java':'Cipher.getInstance("RSA/ECB/OAEPWithSHA-256AndMGF1Padding");'}
        report=self.scan(files)
        findings={f['finding_id']:f for f in report['findings']}
        for task in report['migration_roadmap']['tasks']:
            self.assertEqual(set(task['algorithms']),{e['algorithm'] for e in task['evidence']})
            self.assertIn(task['path'],files)
            self.assertTrue(task['components_to_change'])
            self.assertTrue(task['validation_tests'])
            for evidence in task['evidence']:
                finding=findings[evidence['finding_id']]
                for field in ('path','line','api','algorithm'): self.assertEqual(evidence[field],finding[field])
                self.assertEqual(evidence['snippet'],finding['source_evidence']['snippet'])
                self.assertIn(evidence['algorithm'],files[evidence['path']].splitlines()[evidence['line']-1])

    def test_changed_input_changes_tasks_without_stale_algorithms_or_paths(self):
        self.scan({'Old.java':FLOW})
        report=self.scan({'New.java':'KeyAgreement.getInstance("ECDH");'})
        task=report['migration_roadmap']['tasks'][0]
        self.assertEqual(task['algorithms'],['ECDH'])
        self.assertEqual(task['path'],'New.java')
        self.assertIn('ML-KEM',task['replacement'])
        self.assertNotIn('Old.java',json.dumps(report['migration_roadmap']))

    def test_repeat_findings_grouped_but_scopes_remain_separate(self):
        code='Signature.getInstance("SHA256withRSA");\nSignature.getInstance("SHA512withRSA");'
        report=self.scan({p:code for p in ['src/main/A.java','src/lessons/A.java','src/test/A.java','samples/A.java']})
        tasks=report['migration_roadmap']['tasks']
        self.assertEqual(len(tasks),4)
        self.assertTrue(all(len(t['evidence'])==2 for t in tasks))
        self.assertEqual(report['migration_roadmap']['scope_counts'],{'application/config; deployment unverified':1,'lesson/example':2,'test':1})

    def test_local_flow_produces_evidenced_prerequisite_and_wave(self):
        tasks=self.scan({'Signing.java':FLOW})['migration_roadmap']['tasks']
        producer=next(t for t in tasks if t['purpose']=='key lifecycle')
        consumer=next(t for t in tasks if t['purpose']=='signature')
        self.assertEqual(consumer['dependencies'],[producer['task_id']])
        self.assertLess(producer['sequence_wave'],consumer['sequence_wave'])
        self.assertIn('signer.initSign(pair.getPrivate())',consumer['dependency_evidence'][0]['evidence'])
        self.assertEqual(consumer['evidence'][0]['enclosing_method'],'sign')

    def test_multiple_operations_on_same_line_do_not_merge_dependencies(self):
        tasks=self.scan({'OneLine.java':FLOW.replace('\n',' ')})['migration_roadmap']['tasks']
        self.assertEqual(len(tasks),2)
        self.assertEqual(sum(bool(t['dependencies']) for t in tasks),1)

    def test_unsupported_flows_do_not_invent_dependencies(self):
        variants=[FLOW.replace('signer.initSign','pair = anotherPair; signer.initSign'),
                  FLOW.replace('signer.initSign','signer = anotherSigner; signer.initSign'),
                  FLOW.replace('KeyPair pair','generator = anotherGenerator; KeyPair pair'),
                  FLOW.replace('Signature signer','} public void other() { Signature signer'),
                  FLOW.replace('pair.getPrivate()','externalKey')]
        for code in variants:
            with self.subTest(code=code):
                tasks=self.scan({'Signing.java':code})['migration_roadmap']['tasks']
                self.assertFalse(any(t['dependencies'] for t in tasks))

    def test_unknown_algorithm_does_not_get_invented_replacement(self):
        task=self.scan({'A.java':'Signature.getInstance(configuration);'})['migration_roadmap']['tasks'][0]
        self.assertEqual(task['algorithms'],['<dynamic>'])
        self.assertEqual(task['purpose'],'resolve algorithm')
        self.assertIn('Needs confirmation',task['replacement'])
        self.assertNotIn('ML-DSA',task['replacement'])

    def test_snippets_redact_other_literals_and_preserve_lines(self):
        code='String secret="private-value";\nSignature.getInstance("SHA256withRSA", "provider-secret");\nString token="another-secret";'
        report=self.scan({'A.java':code})
        encoded=json.dumps(report)
        for value in ('private-value','provider-secret','another-secret'): self.assertNotIn(value,encoded)
        evidence=report['migration_roadmap']['tasks'][0]['evidence'][0]
        self.assertIn('2: Signature.getInstance("SHA256withRSA", "[redacted]")',evidence['snippet'])

    def test_empty_and_symmetric_inputs_do_not_invent_pq_tasks(self):
        for files in ({},{'A.java':'Cipher.getInstance("AES/GCM/NoPadding");'},{'A.java':'Signature.getInstance("ML-DSA");'}):
            self.assertEqual(self.scan(files)['migration_roadmap']['tasks'],[])

    def test_exports_preserve_findings_csv_and_unknown_priority(self):
        report=self.scan({'src/main/Signing.java':FLOW})
        with tempfile.TemporaryDirectory() as directory:
            write_reports(report,directory)
            out=Path(directory)
            roadmap=json.loads((out/'migration_roadmap.json').read_text(encoding='utf-8'))
            self.assertEqual(roadmap,report['migration_roadmap'])
            self.assertIn('source_path',(out/'review_inventory.csv').read_text())
            self.assertIn('src/main/Signing.java:5',(out/'assessment.md').read_text(encoding='utf-8'))
            self.assertIn('signer.initSign',(out/'migration_roadmap.md').read_text(encoding='utf-8'))
            self.assertEqual(json.loads((out/'assessment.json').read_text(encoding='utf-8'))['findings'],report['findings'])
            for task in roadmap['tasks']:
                self.assertEqual(task['qes'],'Needs confirmation')
                self.assertEqual(task['target_date'],'Needs confirmation')


if __name__=='__main__': unittest.main()
