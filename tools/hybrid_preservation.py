"""Exact current hybrid -> 28 November approved predecessor views.

Only explicit historical readers use this layer; current hybrid checks read
production. This preserves bytes and software behavior, not game mechanics.
"""
import builtins
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import types
ROOT = Path(__file__).resolve().parents[1]
BASE_COMMIT = '6a2df06c585daac2ee00b567fc29c7a87a24e36a'
BASE_FILES = {'index.html': (385890, 'dc1d88160730addbcf1bb2cbafac40fe84627b7572950f529775c6b0c14d21f8'), 'heroic-crafting-print.html': (4604, '8c2af4d08c95b43ed7bd52d70918c57adf4370441119ca9466a373f0809f0b36'), 'endgame-stacking-audit.html': (27162, '35e4b0202b8a283a1ecbd1948e30f932ded969681515e8be2d8a7cadc97d5149'), 'tools/wisdom_loadout.py': (58065, '111d612d66f95d5566876f675bba754831b1a7093c900d55bd59fe320e34fa97'), 'tools/build_stacking_audit.py': (35210, '1df6abc9c0c117e706b66118a198fa80f651d0a84a42f82250227d3b06c3f560'), 'tools/fixtures/wisdom-loadout/selection.json': (348991, '416f28f0aed634ac2c8acf99cc1e1d9dd358369946290094f966bab8ba80fe41'), 'tools/selected_recipe_preservation.py': (8669, '3ba3c9eef01c764c6728fbe45ad8deaf272b44bb23fb104290c42bc0adb3746d')}
PRESERVED_COUNT = 236
PRESERVED_SHA = '2d3f9c4dfbca1e1be79857597e603f4dae69226f4673f71d41dc978775303d2f'
FIXTURE = ROOT / 'tools/fixtures/hybrid-preservation/scope.json'
REVIEWED_PATHS = tuple(BASE_FILES)

def sha(raw):
    return sha256(raw if isinstance(raw, bytes) else raw.encode()).hexdigest()

def load_scope():
    return _validate_scope(json.loads(FIXTURE.read_bytes()))

def _validate_scope(scope):
    assert scope['schema'] == 'hybrid-exact-reversal-v1'
    assert scope['baseline_commit'] == BASE_COMMIT
    assert set(scope['files']) == set(BASE_FILES)
    for path, expected in BASE_FILES.items():
        row = scope['files'][path]
        assert (row['baseline_bytes'], row['baseline_sha256']) == expected, path
    return scope

def preserved_files():
    data = json.loads((FIXTURE.parent / 'preserved.json').read_bytes())
    assert len(data) == PRESERVED_COUNT
    assert sha(json.dumps(data, sort_keys=True, separators=(',', ':'))) == PRESERVED_SHA
    return data

def validate_preserved_files():
    for path, row in preserved_files().items():
        raw = (ROOT / path).read_bytes()
        assert (len(raw), sha(raw)) == (row['bytes'], row['sha256']), path
    return True

@lru_cache(maxsize=16)
def _restore_exact(path, raw, scope_raw):
    return restore_file(path, raw, scope=_validate_scope(json.loads(scope_raw)))

def restore_file(path, raw, *, scope=None):
    raw = raw if isinstance(raw, bytes) else raw.encode()
    # Reverse only the exact authorized .8 files before the fixed hybrid scope.
    from bow_ruby_preservation import predecessor_file_bytes
    raw = predecessor_file_bytes(path, raw)
    if scope is None:
        return _restore_exact(path, raw, FIXTURE.read_bytes())
    row = scope['files'][path]
    assert (len(raw), sha(raw)) == (row['current_bytes'], row['current_sha256']), path
    text = raw.decode()
    for change in reversed(row['reviewed_replacements']):
        assert change['after'] and change['before'] != change['after']
        assert text.count(change['after']) == 1, (path, 'unique after-context')
        text = text.replace(change['after'], change['before'], 1)
    assert (len(text.encode()), sha(text)) == BASE_FILES[path], (path, 'fixed approved checkpoint')
    return text

def checkpoint_file_bytes(path):
    raw = (ROOT / path).read_bytes()
    return restore_file(path, raw).encode() if path in BASE_FILES else raw

def checkpoint_file_text(path):
    return checkpoint_file_bytes(path).decode()

class HistoricalPath(type(Path())):
    def read_bytes(self):
        try:
            relative = str(self.relative_to(ROOT))
        except ValueError:
            return super().read_bytes()
        return checkpoint_file_bytes(relative)
    def read_text(self, encoding=None, errors=None):
        return self.read_bytes().decode(encoding or 'utf-8', errors or 'strict')

def _module(name, deps):
    path = 'tools/' + name + '.py'
    source = checkpoint_file_bytes(path)
    if path not in BASE_FILES:
        expected = preserved_files()[path]
        assert (len(source), sha(source)) == (expected['bytes'], expected['sha256']), path
    module = types.ModuleType('_hybrid_checkpoint_' + name)
    module.__file__ = str(ROOT / path)
    module.__checkpoint_sha256__ = sha(source)
    def historical_import(import_name, globals=None, locals=None, fromlist=(), level=0):
        if level == 0 and import_name == 'pathlib':
            return types.SimpleNamespace(Path=HistoricalPath)
        if level == 0 and import_name in deps:
            return deps[import_name]
        return builtins.__import__(import_name, globals, locals, fromlist, level)
    module.__dict__['__builtins__'] = {**vars(builtins), '__import__': historical_import}
    exec(compile(source, module.__file__, 'exec'), module.__dict__)
    return module

@lru_cache(maxsize=1)
def _historical_modules():
    deps = {}
    for name in ('selected_recipe_preservation', 'sinew_rocard', 'wisdom_loadout', 'build_stacking_audit'):
        deps[name] = _module(name, deps)
    return deps

def historical_module(name):
    for path in BASE_FILES:
        checkpoint_file_bytes(path)
    # Sinew remains immutable; reread it even after cached compilation.
    path = 'tools/sinew_rocard.py'
    row = preserved_files()[path]
    raw = (ROOT / path).read_bytes()
    assert (len(raw), sha(raw)) == (row['bytes'], row['sha256']), path
    return _historical_modules()[name]
