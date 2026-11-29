"""Fail-closed Pages gate against the published release, at deployment time."""
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
from urllib.request import Request, urlopen
import argparse, json, os
from build_snapshot import current_build
from check_release_stamp import validate

ROOT = Path(__file__).resolve().parents[1]
URL = 'https://eddiefiggie.github.io/eddiefiggie-int-longbow-guide/'

def content(root=ROOT):
    # Current root pages and their local display assets; published archives and
    # research/maintenance documents are not silently treated as current pages.
    paths = {p.name for p in root.glob('*.html')}
    paths.update(('field-guide.pdf', 'field-guide-manifest.json'))
    class Assets(HTMLParser):
        def handle_starttag(self, tag, attrs):
            a = dict(attrs)
            value = a.get('src') or (a.get('href') if tag == 'link' else None)
            if not value or urlsplit(value).scheme or value.startswith('//'): return
            path = unquote(urlsplit(value).path)
            if path: paths.add(path)
    parser = Assets()
    for path in sorted(paths.copy()):
        if path.endswith('.html'): parser.feed((root/path).read_text())
    for path in paths:
        assert (root/path).resolve().is_relative_to(root.resolve()), ('Asset outside release', path)
        assert (root/path).is_file(), ('Missing release asset', path)
    return {'build': current_build((root/'index.html').read_text()),
            'files': {p: sha256((root/p).read_bytes()).hexdigest() for p in sorted(paths)}}

def validate_deployment(previous, current, manifest, previous_manifest, now):
    # Equal stamps are only administrative reruns if the actual current reader
    # content is identical, not merely because someone reused the build label.
    assert current_build(current) == manifest['build'], 'Release manifest build'
    if current_build(previous) == manifest['build']:
        assert previous == current, 'Same-build guide content changed'
        assert previous_manifest is not None, 'Missing published content manifest'
        assert previous_manifest == manifest, 'Same-build assets/PDF content changed'
        return True
    return validate(previous, current, now)

def fetch(url):
    nonce = os.environ.get('GITHUB_RUN_ID', 'local')+'-'+os.environ.get('GITHUB_RUN_ATTEMPT', '1')
    request = Request(url+'?release-check='+nonce, headers={'Cache-Control':'no-cache'})
    with urlopen(request, timeout=30) as response:
        assert response.status == 200, 'Published evidence unavailable'
        return response.read().decode('utf-8')

def check(root=ROOT, read=fetch, now=None):
    actual = content(root)
    recorded = json.loads((root/'release-content.json').read_text())
    assert recorded == actual, 'Stale or incomplete release-content.json; regenerate and review'
    previous = read(URL+'index.html')
    old = json.loads(read(URL+'release-content.json')) if current_build(previous) == actual['build'] else None
    validate_deployment(previous, (root/'index.html').read_text(), actual, old,
                        now or datetime.now(timezone.utc))
    print('Pages Pacific-date and published-content gate passed.')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(); parser.add_argument('--write', action='store_true')
    if parser.parse_args().write:
        (ROOT/'release-content.json').write_text(json.dumps(content(), indent=2)+'\n')
    else: check()
