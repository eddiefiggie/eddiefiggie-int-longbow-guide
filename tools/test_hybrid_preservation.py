"""Actual hybrid bytes reverse exactly; prior tests retain their original proofs."""
import copy
import json
import re
from pathlib import Path
import sys
import unittest
from unittest.mock import patch
import hybrid_preservation as p


class HybridPreservationTests(unittest.TestCase):
    def test_exact_predecessor_and_all_immutable_files(self):
        scope = p.load_scope()
        self.assertEqual(scope['baseline_commit'], '6a2df06c585daac2ee00b567fc29c7a87a24e36a')
        self.assertTrue(p.validate_preserved_files())
        for path, expected in p.BASE_FILES.items():
            raw = (p.ROOT / path).read_bytes()
            old = p.restore_file(path, raw)
            self.assertEqual((len(old.encode()), p.sha(old)), expected)
            roundtrip = old
            for change in scope['files'][path]['reviewed_replacements']:
                self.assertEqual(roundtrip.count(change['before']), 1)
                roundtrip = roundtrip.replace(change['before'], change['after'], 1)
            from bow_ruby_preservation import predecessor_file_bytes
            self.assertEqual(roundtrip.encode(), predecessor_file_bytes(path, raw))

    def test_stale_extra_and_rehashed_mutations_cannot_change_fixed_predecessor(self):
        for path in p.BASE_FILES:
            current = (p.ROOT / path).read_text()
            scope = p.load_scope()
            mutants = [current + '\n']
            changes = scope['files'][path]['reviewed_replacements']
            if changes:
                mutants.append(p.checkpoint_file_text(path))
                from bow_ruby_preservation import predecessor_file_bytes
                prior = predecessor_file_bytes(path, current.encode()).decode()
                self.assertEqual(prior.count(changes[0]['after']), 1)
                duplicate = prior.replace(changes[0]['after'], changes[0]['after'] * 2, 1)
                self.assertNotEqual(duplicate, prior)
                mutants.append(duplicate)
            for mutant in mutants:
                with self.subTest(path=path):
                    with self.assertRaises(AssertionError):
                        p.restore_file(path, mutant)
                    forged = copy.deepcopy(scope)
                    forged['files'][path]['current_bytes'] = len(mutant.encode())
                    forged['files'][path]['current_sha256'] = p.sha(mutant)
                    with self.assertRaises(AssertionError):
                        p.restore_file(path, mutant, scope=forged)

    def test_isolated_historical_renderer_never_replaces_current_import(self):
        import wisdom_loadout
        import sinew_rocard
        before = {name:sys.modules[name] for name in ('wisdom_loadout','sinew_rocard')}
        old = p.historical_module('wisdom_loadout')
        self.assertIsNot(old, wisdom_loadout)
        self.assertEqual(old.__checkpoint_sha256__, p.BASE_FILES['tools/wisdom_loadout.py'][1])
        self.assertNotEqual(old.load()['schema'], wisdom_loadout.load()['schema'])
        self.assertEqual(before, {name:sys.modules[name] for name in before})

    def test_cached_source_and_scope_changes_are_reread(self):
        p.historical_module('wisdom_loadout')
        original = Path.read_bytes
        for target in (p.ROOT/'tools/wisdom_loadout.py', p.ROOT/'tools/sinew_rocard.py'):
            def changed(path):
                raw = original(path)
                return raw + b'\n' if path == target else raw
            with patch.object(Path, 'read_bytes', changed), self.assertRaises(AssertionError):
                p.historical_module('wisdom_loadout')
        scope = p.load_scope()
        scope['files']['index.html']['current_bytes'] += 1
        raw_scope = json.dumps(scope).encode()
        def changed(path):
            return raw_scope if path == p.FIXTURE else original(path)
        with patch.object(Path, 'read_bytes', changed), self.assertRaises(AssertionError):
            p.checkpoint_file_bytes('index.html')

    def test_existing_scope_and_complete_older_reversal_stay_literal(self):
        import selected_recipe_preservation as selected
        self.assertEqual(p.checkpoint_file_bytes('tools/fixtures/selected-recipes-preservation/scope.json'),
                         (p.ROOT/'tools/fixtures/selected-recipes-preservation/scope.json').read_bytes())
        for path, expected in selected.BASE_FILES.items():
            raw = selected.checkpoint_file_bytes(path)
            self.assertEqual((len(raw), selected.sha(raw)), expected)

    def test_current_early_xp_block_remains_literal(self):
        actual = (p.ROOT/'index.html').read_text()
        old = p.checkpoint_file_text('index.html')
        pattern = r'<(section|aside|div) id="early-xp-options".*?</\1>'
        previous = re.search(pattern, old, re.S)
        self.assertIsNotNone(previous)
        self.assertEqual(re.search(pattern, actual, re.S)[0], previous[0])
