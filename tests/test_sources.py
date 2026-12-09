import copy
import datetime as dt
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('check_sources', ROOT/'scripts/check_sources.py')
sources = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sources)


class SourceReviewTests(unittest.TestCase):
    def setUp(self):
        self.source = {'id':'synthetic','url':'https://example.invalid/', 'kind':'living',
                       'reviewed_at':'2026-12-09','review_scope':'Read the relevant normative section.'}

    def result(self, source=None, date='2026-12-09'):
        return sources.review_dates([source or self.source], dt.date.fromisoformat(date))['results'][0]

    def test_baseline_and_http_success_are_not_semantic_reviews(self):
        record = {'id':'old','url':'https://example.invalid/','baseline_date':'2026-12-09',
                  'checked_at':'2026-12-09','http_status':200}
        self.assertEqual(self.result(record)['status'],'unreviewed')

    def test_exact_review_window_boundary_and_future_date(self):
        self.source['refresh_days'] = 1
        self.assertEqual(self.result()['status'],'within-window')
        self.assertEqual(self.result(date='2026-12-10')['status'],'review-due')
        self.assertEqual(self.result(date='2026-12-08')['status'],'future-review-date')

    def test_malformed_dates_scope_and_policy_are_rejected(self):
        for key,value in [('reviewed_at','yesterday'),('reviewed_at','2026-02-30'),
                          ('reviewed_at',20261209),('review_scope',''),('refresh_days',False),
                          ('refresh_days',0),('refresh_days',-1)]:
            record=copy.deepcopy(self.source)
            record[key]=value
            self.assertEqual(self.result(record)['status'],'invalid',(key,value))

    def test_review_status_never_mutates_registry(self):
        before=copy.deepcopy(self.source)
        self.result(date='2027-12-09')
        self.assertEqual(before,self.source)

    def test_offline_cli_writes_a_new_report_and_preserves_registry(self):
        registry=ROOT/'skills/cyber-audit/references/sources.json'
        before=registry.read_bytes()
        with tempfile.TemporaryDirectory() as tmp:
            output=Path(tmp)/'status.json'
            run=subprocess.run([sys.executable,'-B',str(ROOT/'scripts/check_sources.py'),
                                '--offline','--as-of','2026-12-09','--out',str(output)],
                               capture_output=True,text=True,timeout=10)
            self.assertIn(run.returncode,(0,2),run.stderr)
            summary=json.loads(run.stdout)
            self.assertEqual(summary['network_requests'],0)
            report=json.loads(output.read_text())
            self.assertEqual(len(report['results']),summary['checked'])
            self.assertEqual(report['kind'],'source-review-status')
        self.assertEqual(registry.read_bytes(),before)


if __name__ == '__main__':
    unittest.main()
