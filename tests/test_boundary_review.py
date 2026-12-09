"""Keep the intentionally vulnerable forward-review fixture reproducible.

These are fixture behavior checks, not measurements of an agent's detection accuracy.
The fixture is never a production implementation.
"""
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('boundary_service', ROOT/'tests/fixtures/boundary_review/service.py')
service = importlib.util.module_from_spec(spec)
spec.loader.exec_module(service)


class BoundaryFixtureTests(unittest.TestCase):
    def test_cache_collision_has_isolated_direct_read_control(self):
        for first, second in [('north', 'south'), ('south', 'north')]:
            s = service.Service()
            first_value = s.preview(first+'-user', '42')
            self.assertEqual(s.preview(second+'-user', '42'), first_value)
            self.assertEqual(s.read(second+'-user', '42'), second+' synthetic contents')
            self.assertNotEqual(s.preview(second+'-user', '42'), s.read(second+'-user', '42'))

    def test_revocation_blocks_direct_access_but_not_pending_worker(self):
        for tenant in ('north', 'south'):
            s = service.Service()
            job = s.enqueue(tenant+'-user', '42')
            s.revoke(tenant+'-user')
            for operation in (s.read, s.preview, s.enqueue):
                with self.assertRaises(PermissionError):
                    operation(tenant+'-user', '42')
            self.assertEqual(s.run_worker(job), tenant+' synthetic contents')

    def test_pending_job_collision_replaces_contents(self):
        s = service.Service()
        first = s.enqueue('north-user', '42')
        pending = s.enqueue('north-user', '42')
        s.run_worker(first)
        replacement = s.enqueue('south-user', '42')
        self.assertEqual(pending, replacement)
        self.assertEqual(s.run_worker(pending), 'south synthetic contents')


if __name__ == '__main__':
    unittest.main()
