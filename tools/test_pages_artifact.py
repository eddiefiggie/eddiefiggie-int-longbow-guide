"""Protect Pages artifact selection across retries of one workflow run."""
import hashlib
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = 'github-pages-${{ github.run_id }}-${{ github.run_attempt }}'

def artifact_names(workflow):
    upload = re.search(r'uses: actions/upload-pages-artifact@v3\n        with:\n          name: ([^\n]+)', workflow)
    deploy = re.search(r'uses: actions/deploy-pages@v4\n        with:\n          artifact_name: ([^\n]+)', workflow)
    if not upload or not deploy:
        raise ValueError('Both upload name and deploy artifact_name must be explicit')
    names = (upload[1], deploy[1])
    if names[0] != names[1] or names[0] != NAME:
        raise ValueError('Upload and deploy must share a run- and attempt-specific name')
    return names

def resolve(template, run, attempt):
    return template.replace('${{ github.run_id }}', str(run)).replace('${{ github.run_attempt }}', str(attempt))

class PagesArtifactTests(unittest.TestCase):
    def setUp(self):
        self.workflow = (ROOT / '.github/workflows/pages.yml').read_text()

    def test_retry_selects_only_its_own_artifact(self):
        upload, deploy = artifact_names(self.workflow)
        artifacts = [resolve(upload, run, attempt) for run, attempt in ((100, 1), (100, 2), (101, 1))]
        self.assertEqual(len(set(artifacts)), 3)
        for run, attempt in ((100, 1), (100, 2), (101, 1)):
            self.assertEqual(artifacts.count(resolve(deploy, run, attempt)), 1)

    def test_default_names_missing_attempt_and_mismatch_are_rejected(self):
        mutants = [
            self.workflow.replace(NAME, 'github-pages'),
            self.workflow.replace('-${{ github.run_attempt }}', ''),
            self.workflow.replace('artifact_name: '+NAME, 'artifact_name: wrong-name'),
            self.workflow.replace('          name: '+NAME+'\n', ''),
            self.workflow.replace('          artifact_name: '+NAME+'\n', ''),
        ]
        for mutant in mutants:
            with self.subTest(mutant=mutant), self.assertRaises(ValueError):
                artifact_names(mutant)

    def test_other_publish_configuration_is_unchanged(self):
        artifact_names(self.workflow)
        from reader_preservation import predecessor
        reviewed = predecessor(self.workflow.encode(), '.github/workflows/pages.yml').decode()
        baseline = reviewed.replace('          name: '+NAME+'\n', '').replace('        with:\n          artifact_name: '+NAME+'\n', '')
        self.assertEqual(hashlib.sha256(baseline.encode()).hexdigest(), '168b4b930f4474439a507955000156abdb18add129d97b7a85620f94905981cc')
