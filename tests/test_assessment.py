import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('assessment', ROOT/'skills/cyber-audit/scripts/assessment.py')
assessment = importlib.util.module_from_spec(spec)
spec.loader.exec_module(assessment)


class AssessmentTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT/'examples/assessment.json').read_text())

    def test_valid_assessment_can_contain_confirmed_defects(self):
        result = assessment.validate(self.data)
        self.assertTrue(result['valid'],result['errors'])
        self.assertGreater(sum(f['status']=='confirmed' for f in self.data['findings']),0)
        self.assertEqual(result['coverage_counts']['tested'],len(self.data['controls']))

    def test_tested_control_requires_evidence_and_executed_cases(self):
        for change in ('evidence','execution'):
            data=copy.deepcopy(self.data)
            data['controls'][0].pop(change)
            self.assertFalse(assessment.validate(data)['valid'])
        for value in (0,False,-1):
            data=copy.deepcopy(self.data)
            data['controls'][0]['execution']['cases_run']=value
            self.assertFalse(assessment.validate(data)['valid'])

    def test_unknown_evidence_reference_rejected(self):
        self.data['findings'][0]['evidence']=['missing']
        self.assertFalse(assessment.validate(self.data)['valid'])

    def test_duplicate_ids_rejected(self):
        for key in ('evidence','controls','findings'):
            data=copy.deepcopy(self.data)
            data[key].append(copy.deepcopy(data[key][0]))
            self.assertFalse(assessment.validate(data)['valid'])

    def test_confirmation_requires_attempt_to_disprove(self):
        self.data['findings'][0]['attempt_to_disprove']=''
        self.assertFalse(assessment.validate(self.data)['valid'])

    def test_untested_and_inapplicable_controls_need_reasons(self):
        for status in ('not-tested','not-applicable','blocked','partial'):
            data=copy.deepcopy(self.data)
            data['controls'][0]['status']=status
            self.assertFalse(assessment.validate(data)['valid'])
            data['controls'][0]['reason']='The requested runtime was not supplied.'
            self.assertTrue(assessment.validate(data)['valid'])

    def test_retested_requires_correction_evidence_and_passing_execution(self):
        finding=self.data['findings'][0]
        finding['status']='retested'
        self.assertFalse(assessment.validate(self.data)['valid'])
        finding['fix_revision']='synthetic-correction'
        finding['retest']=copy.deepcopy(self.data['controls'][0]['execution'])
        finding['retest']['outcome']='pass'
        finding['retest_evidence']=finding['evidence'][:]
        self.assertTrue(assessment.validate(self.data)['valid'])
        finding['retest']['outcome']='fail'
        self.assertFalse(assessment.validate(self.data)['valid'])

    def test_malformed_records_fail_without_an_exception(self):
        for key,value in [('evidence',[None]),('controls',[[]]),('findings','bad'),('target',[]),('limitations',None)]:
            data=copy.deepcopy(self.data)
            data[key]=value
            self.assertFalse(assessment.validate(data)['valid'])
        self.data['findings'][0].update(status='retested',retest='bad')
        self.assertFalse(assessment.validate(self.data)['valid'])

    def test_example_evidence_hashes_match_delivered_bytes(self):
        for evidence in self.data['evidence']:
            raw=(ROOT/evidence['source']).read_bytes()
            self.assertEqual(hashlib.sha256(raw).hexdigest(),evidence['sha256'])
            result=json.loads(raw)
            for name,sha in result['sha256'].items():
                self.assertEqual(hashlib.sha256((ROOT/'tests/fixtures/review_lab'/name).read_bytes()).hexdigest(),sha)

    def test_lab_reproduces_defects_and_legitimate_controls(self):
        run=subprocess.run([sys.executable,'-I','-B',str(ROOT/'examples/review_lab.py')],
                           capture_output=True,text=True,timeout=10,check=True)
        result=json.loads(run.stdout)
        self.assertEqual(result['case_count'],len(result['results']))
        self.assertEqual(result['failed'],0)
        kinds={r['kind'] for r in result['results']}
        self.assertTrue({'F1','F2','F3','legitimate','denial-control','needs-context-single-use-policy'} <= kinds)
        self.assertTrue(all(r['observed']==r['expected_current_behavior'] for r in result['results']))

    def add_reviews(self):
        for finding in self.data['findings']:
            if finding['status'] not in {'confirmed', 'fixed', 'retested'}:
                continue
            finding['independent_review'] = {
                'author': 'reviewer-a', 'reviewer': 'reviewer-b',
                'method': 'Fresh context; source trace and independent synthetic checks.',
                'rationale': 'The owner check is absent on the reachable worker path.',
                'reviewed_revision': self.data['target']['revision'],
                'decision': 'supported', 'evidence': finding['evidence'][:],
            }

    def test_strict_review_is_opt_in_and_requires_distinct_reviewers(self):
        self.assertTrue(assessment.validate(self.data)['valid'])
        self.assertFalse(assessment.validate(self.data, True)['valid'])
        self.add_reviews()
        self.assertTrue(assessment.validate(self.data, True)['valid'])
        self.data['findings'][0]['independent_review']['reviewer'] = ' REVIEWER-A '
        self.assertFalse(assessment.validate(self.data, True)['valid'])

    def test_independent_review_cannot_confirm_unresolved_or_stale_evidence(self):
        self.add_reviews()
        for key, value in [('decision', 'unresolved'), ('decision', 'refuted'),
                           ('reviewed_revision', 'older-revision'), ('evidence', ['missing']),
                           ('rationale', ''), ('reviewer', None)]:
            data = copy.deepcopy(self.data)
            data['findings'][0]['independent_review'][key] = value
            self.assertFalse(assessment.validate(data)['valid'], (key, value))

    def test_review_of_fix_is_bound_to_correction_revision(self):
        self.add_reviews()
        finding = self.data['findings'][0]
        finding.update(status='fixed', fix_revision='fixed-revision')
        self.assertFalse(assessment.validate(self.data, True)['valid'])
        finding['independent_review']['reviewed_revision'] = 'fixed-revision'
        self.assertTrue(assessment.validate(self.data, True)['valid'])

    def test_malformed_independent_review_fails(self):
        for malformed in (None, [], '', False):
            self.data['findings'][0]['independent_review'] = malformed
            self.assertFalse(assessment.validate(self.data)['valid'])


@unittest.skipUnless(hasattr(os, 'O_NOFOLLOW') and os.open in os.supports_dir_fd,
                     'Safe descriptor-relative byte verification unavailable')
class EvidenceIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()
        (self.root/'raw').mkdir()
        self.payload = b'synthetic observation; never a real credential\n'
        (self.root/'raw'/'result.json').write_bytes(self.payload)
        self.data = {'evidence': [{'id': 'e1', 'source': 'raw/result.json',
                                   'sha256': hashlib.sha256(self.payload).hexdigest()}]}

    def test_integrity_checks_bytes_without_returning_contents(self):
        result = assessment.verify_evidence(self.data, self.root)
        self.assertTrue(result['valid'], result)
        self.assertEqual(result['checked'], 1)
        self.assertEqual(result['bytes_read'], len(self.payload))
        self.assertNotIn(self.payload.decode().strip(), json.dumps(result))
        (self.root/'raw'/'result.json').write_bytes(b'altered')
        self.assertFalse(assessment.verify_evidence(self.data, self.root)['valid'])

    def test_explicit_local_path_overrides_remote_source_without_fetching(self):
        self.data['evidence'][0].update(source='https://example.invalid/evidence', local_path='raw/result.json')
        self.assertTrue(assessment.verify_evidence(self.data, self.root)['valid'])
        del self.data['evidence'][0]['local_path']
        self.assertFalse(assessment.verify_evidence(self.data, self.root)['valid'])

    def test_traversal_absolute_windows_url_and_symlinks_are_refused(self):
        (self.root/'linked').symlink_to(self.root/'raw', target_is_directory=True)
        (self.root/'file-link').symlink_to(self.root/'raw'/'result.json')
        for path in ('../result.json', '/etc/passwd', 'C:/temp/x', 'raw\\result.json',
                     'file:///tmp/x', 'raw//result.json', './raw/result.json',
                     'linked/result.json', 'file-link'):
            data = copy.deepcopy(self.data)
            data['evidence'][0]['source'] = path
            self.assertFalse(assessment.verify_evidence(data, self.root)['valid'], path)

    def test_size_budget_missing_files_and_empty_sets_are_not_success(self):
        self.assertFalse(assessment.verify_evidence(self.data, self.root, max_bytes=3)['valid'])
        data = copy.deepcopy(self.data)
        data['evidence'].append(copy.deepcopy(data['evidence'][0]))
        self.assertFalse(assessment.verify_evidence(data, self.root, max_total_bytes=len(self.payload))['valid'])
        self.assertFalse(assessment.verify_evidence({'evidence': []}, self.root)['valid'])
        (self.root/'raw'/'result.json').unlink()
        self.assertFalse(assessment.verify_evidence(self.data, self.root)['valid'])

    def test_growing_file_cannot_exceed_read_budget(self):
        path = self.root/'raw'/'result.json'
        path.write_bytes(b'abcd')
        self.data['evidence'][0]['sha256'] = hashlib.sha256(b'abcd').hexdigest()
        self.assertTrue(assessment.verify_evidence(self.data, self.root, max_bytes=4, max_total_bytes=4)['valid'])
        original_read = os.read
        grew = False

        def grow_then_read(fd, size):
            nonlocal grew
            if not grew:
                with path.open('ab') as stream:
                    stream.write(b'efgh')
                grew = True
            return original_read(fd, size)

        with mock.patch.object(os, 'read', side_effect=grow_then_read):
            result = assessment.verify_evidence(self.data, self.root, max_bytes=4, max_total_bytes=4)
        self.assertFalse(result['valid'])
        self.assertLessEqual(result['bytes_read'], 4)

    @unittest.skipUnless(hasattr(os, 'mkfifo'), 'FIFO unavailable')
    def test_fifo_cannot_block_verification(self):
        os.mkfifo(self.root/'pipe')
        self.data['evidence'][0]['source'] = 'pipe'
        self.assertFalse(assessment.verify_evidence(self.data, self.root)['valid'])

    def test_platform_without_nofollow_fails_closed(self):
        with mock.patch.object(os, 'supports_dir_fd', set()):
            result = assessment.verify_evidence(self.data, self.root)
        self.assertFalse(result['valid'])
        self.assertEqual(result['checked'], 0)

    def test_linked_root_or_ancestor_is_refused(self):
        data = copy.deepcopy(self.data)
        data['evidence'][0]['source'] = 'result.json'
        self.assertTrue(assessment.verify_evidence(data, self.root/'raw')['valid'])
        (self.root/'linked-root').symlink_to(self.root/'raw', target_is_directory=True)
        self.assertFalse(assessment.verify_evidence(data, self.root/'linked-root')['valid'])
        (self.root/'parent-link').symlink_to(self.root, target_is_directory=True)
        self.assertFalse(assessment.verify_evidence(data, self.root/'parent-link'/'raw')['valid'])

    def test_cli_performs_opt_in_integrity_check(self):
        path = self.root/'assessment.json'
        data = json.loads((ROOT/'examples/assessment.json').read_text())
        path.write_text(json.dumps(data))
        run = subprocess.run([sys.executable, '-I', '-B', str(ROOT/'skills/cyber-audit/scripts/assessment.py'),
                              str(path), '--evidence-root', str(ROOT)], capture_output=True, text=True, timeout=10)
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertGreater(json.loads(run.stdout)['evidence_integrity']['checked'], 0)


if __name__ == '__main__':
    unittest.main()
