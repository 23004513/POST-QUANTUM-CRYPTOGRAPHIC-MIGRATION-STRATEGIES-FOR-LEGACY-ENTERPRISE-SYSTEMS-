import unittest
import test_roadmap
FLOW = test_roadmap.FLOW


class PriorityTests(unittest.TestCase):
    scan=test_roadmap.RoadmapTests.scan

    def tasks(self,files): return self.scan(files)['migration_roadmap']['tasks']

    def test_actionable_then_lifecycle_then_unresolved(self):
        tasks=self.tasks({'A.java':'Signature.getInstance("SHA256withRSA");','B.java':'KeyFactory.getInstance("RSA");','C.java':'Signature.getInstance(config);'})
        self.assertEqual([t['priority']['order'] for t in tasks],[1,2,None])

    def test_ties_are_not_broken_by_filename_or_count(self):
        tasks=self.tasks({'Z.java':'Signature.getInstance("SHA256withRSA");'*3,'A.java':'Signature.getInstance("SHA256withECDSA");'})
        self.assertEqual(len(tasks),2)
        self.assertTrue(all(t['priority']['order']==1 and t['priority']['tied'] for t in tasks))

    def test_endpoint_clue_is_local_not_confirmed_exposure(self):
        code='class C {\n@GetMapping("/sign")\npublic void sign() { Signature.getInstance("SHA256withRSA"); }\npublic void other() { Signature.getInstance("SHA256withECDSA"); }\n}'
        tasks=self.tasks({'C.java':code})
        rsa=next(t for t in tasks if t['algorithms']==['SHA256withRSA'])
        ec=next(t for t in tasks if t['algorithms']==['SHA256withECDSA'])
        self.assertEqual(rsa['priority']['order'],1)
        self.assertEqual(ec['priority']['order'],2)
        self.assertEqual(rsa['priority']['endpoint_clues'][0]['line'],2)
        self.assertFalse(ec['priority']['endpoint_clues'])
        self.assertIn('does not establish internet exposure',rsa['priority']['reason'])

    def test_dependencies_take_precedence_over_role(self):
        tasks=self.tasks({'Signing.java':FLOW})
        key=next(t for t in tasks if t['purpose']=='key lifecycle')
        sig=next(t for t in tasks if t['purpose']=='signature')
        self.assertLess(key['priority']['order'],sig['priority']['order'])
        self.assertIn('Promoted',key['priority']['reason'])

    def test_scope_and_webgoat_status_no_confirmed_production(self):
        r=self.scan({'README.md':'WebGoat is deliberately insecure','lessons/A.java':FLOW,'src/test/A.java':FLOW,'src/main/A.java':FLOW})['migration_roadmap']
        self.assertEqual(r['priority_order']['production_status'],'No confirmed production PQ migration candidates')
        self.assertEqual(r['priority_order']['confirmed_production_count'],0)
        self.assertEqual({t['priority']['scope'] for t in r['tasks']},{'lessons/examples','tests','possible production candidates'})
        self.assertEqual(sum(t['priority']['order']==1 for t in r['tasks']),3)

    def test_different_zip_no_stale_tasks(self):
        self.tasks({'Old.java':FLOW})
        tasks=self.tasks({'New.java':'KeyAgreement.getInstance("ECDH");'})
        self.assertEqual(len(tasks),1)
        self.assertEqual(tasks[0]['path'],'New.java')
        self.assertEqual(tasks[0]['priority']['order'],1)
        self.assertIn('ML-KEM',tasks[0]['replacement'])

    def test_unknown_signature_name_not_assumed_quantum_relevant(self):
        task=self.tasks({'A.java':'Signature.getInstance("CustomFutureAlgorithm");'})[0]
        self.assertEqual(task['priority']['quantum_relevance'],'Needs confirmation')
        self.assertEqual(task['priority']['evidence_key'][0],2)

    def test_config_is_context_only(self):
        r=self.scan({'A.java':'Signature.getInstance("SHA256withRSA");','application.properties':'server.ssl.enabled=false'})['migration_roadmap']
        self.assertEqual(len(r['priority_order']['configuration_clues']),1)
        self.assertEqual(r['tasks'][0]['priority']['evidence_key'],[0,1])

    def test_cycle_is_unranked(self):
        from priority import rank_tasks
        tasks=self.tasks({'A.java':FLOW})
        tasks[0]['dependencies']=[tasks[1]['task_id']]
        tasks[1]['dependencies']=[tasks[0]['task_id']]
        rank_tasks(tasks,{'findings':[]})
        self.assertTrue(all(t['priority']['order'] is None for t in tasks))

    def test_ranked_export_contains_order_reasons_and_scope(self):
        from roadmap import roadmap_markdown
        r=self.scan({'examples/A.java':FLOW})['migration_roadmap']
        text=roadmap_markdown(r)
        for value in ('Priority 1','Priority 2','Reason:','Strategy:','Confirmations:','lessons/examples','No confirmed production PQ migration candidates'):
            self.assertIn(value,text)

    def test_endpoint_text_in_string_or_comment_is_not_evidence(self):
        for prefix in ('// @GetMapping("/foo")\n','String note = "@GetMapping";\n'):
            task=self.tasks({'A.java':'class A { '+prefix+'public void sign() { Signature.getInstance("SHA256withRSA"); }}'})[0]
            self.assertEqual(task['priority']['endpoint_clues'],[])

    def test_pq_variants_hashes_and_hmac_never_become_migration_tasks(self):
        for algorithm in ('ML-DSA','ML-DSA-65','ML_DSA_87','MLDSA44','SLH_DSA_SHA2_128S','HashML-DSA-65','ML-KEM-768'):
            with self.subTest(algorithm=algorithm):
                report=self.scan({'A.java':f'Signature.getInstance("{algorithm}");'})
                self.assertEqual(report['findings'][0]['category'],'pqc-reference')
                self.assertEqual(report['migration_roadmap']['tasks'],[])
        report=self.scan({'A.java':'MessageDigest.getInstance("SHA-256"); Mac.getInstance("HmacSHA256"); MessageDigest.getInstance("MD5");'})
        self.assertEqual(report['migration_roadmap']['tasks'],[])

    def test_unknown_named_signature_requires_confirmation_without_replacement(self):
        task=self.tasks({'A.java':'Signature.getInstance("VendorSignature");'})[0]
        self.assertIsNone(task['priority']['order'])
        self.assertIn('Needs confirmation',task['replacement'])
        self.assertNotIn('ML-DSA',task['replacement'])

    def test_same_input_stable_across_zip_member_order(self):
        files={'B.java':'Signature.getInstance("SHA256withRSA");','A.java':'KeyAgreement.getInstance("ECDH");'}
        first=self.tasks(files); second=self.tasks(dict(reversed(list(files.items()))))
        self.assertEqual([(t['path'],t['priority']) for t in first],[(t['path'],t['priority']) for t in second])


if __name__=='__main__': unittest.main()
