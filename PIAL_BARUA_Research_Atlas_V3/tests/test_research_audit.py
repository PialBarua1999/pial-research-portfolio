"""Offline unit tests: nothing is fetched from real GitHub during tests."""
import hashlib
import json
import unittest
from scripts.audit_research import (
    audit_one_repo, build_audit, excerpt, parse_readme, safe_path,
)

SHA = 'a' * 40
REPO = {'name': 'Future-Research', 'default_branch': 'main', 'description': 'A documented simulation study'}
README = '''# Future Research
## Research Objectives
Explore reproducible simulation experiments across a synthetic workload and document limitations.
## Methodology
We use a seed-controlled simulation with an explicit baseline and a reproducible configuration file.
## Novelty
Our proposed research contribution is an auditable report; novelty against all existing literature is not established.
## Results
The preliminary simulation is a demonstration; no performance figures have been independently reproduced.
## Limitations
This pilot uses synthetic data; conclusions must not be generalized to measured deployment performance.
## Future Work
We plan to validate synthetic outcomes against later real operational measurements and additional baselines.
'''
METRIC = '{"experiment": "synthetic", "count": 4, "scope": "illustrative only"}\n'
RESULT_QUOTE = '"experiment": "synthetic", "count": 4'


class TestAudit(unittest.TestCase):
    def test_readme_extract(self):
        data = parse_readme(README)
        for key in ('goal', 'methodology', 'contribution', 'limitations', 'future_work', 'results'):
            self.assertIn(key, data, key)
        self.assertIn('not established', data['contribution']['text'])
        self.assertIn('independently reproduced', data['results']['text'])

    def test_paths_truncated(self):
        self.assertTrue(safe_path('results/summary.json'))
        for path in ('../../secret', '/etc/passwd', './README.md', 'diagram.png', 'https://example.org/a.json'):
            self.assertFalse(safe_path(path), path)
        self.assertTrue(excerpt('word ' * 200).endswith('…'))

    def test_verified_quote_and_file_integrity_but_not_reproduction(self):
        manifest = {'schema_version': 1,
                    'fields': {'goal': {'source': 'README.md', 'quote': 'Explore reproducible simulation experiments across a synthetic workload and document limitations.'},
                               'contribution': {'source': 'README.md', 'quote': 'Our proposed research contribution is an auditable report; novelty against all existing literature is not established.'}},
                    'results': [{'source': 'results/metrics.json', 'quote': RESULT_QUOTE,
                                 'sha256': hashlib.sha256(METRIC.encode()).hexdigest()}]}
        resources = {'README.md': README, 'portfolio.research.json': json.dumps(manifest), 'results/metrics.json': METRIC}
        case = audit_one_repo(REPO, SHA, resources.get)
        self.assertEqual(case['source_checked_artifacts'], 1)
        self.assertEqual(case['fields']['goal']['check'], 'Exact source quote matched')
        self.assertEqual(case['results'][0]['check'], 'Exact quote + SHA-256 artifact match; result not reproduced')
        self.assertIn('/blob/' + SHA + '/results/metrics.json', case['results'][0]['source_url'])

    def test_wrong_sha_skips_manifest_result(self):
        m = {'schema_version': 1, 'results': [{'source': 'results/metrics.json', 'quote': RESULT_QUOTE, 'sha256': '0' * 64}]}
        case = audit_one_repo(REPO, SHA, {'README.md': README, 'portfolio.research.json': json.dumps(m), 'results/metrics.json': METRIC}.get)
        self.assertEqual(case['source_checked_artifacts'], 0)
        self.assertIn('README-reported', case['results'][0]['check'])

    def test_missing_readme_is_transparently_unavailable(self):
        case = audit_one_repo(REPO, SHA, lambda path: None)
        self.assertEqual(case['audit_state'], 'readme_not_available')
        self.assertFalse(case['fields'])
        self.assertFalse(case['results'])

    def test_build_safety(self):
        def get_head(name, branch): return SHA
        def fake_file(name, sha, path): return {'README.md': README}.get(path)
        data = build_audit([REPO, {'name': '../bad'}, REPO | {'name': 'private', 'private': True}], fake_file, get_head)
        self.assertEqual(len(data['case_studies']), 1)
        self.assertIn('peer review', data['disclaimer'])


if __name__ == '__main__':
    unittest.main()
