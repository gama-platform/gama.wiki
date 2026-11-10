"""Portable regression tests: no external network access or repository edits."""
import importlib
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import urllib.error

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
docs = importlib.import_module('docs')
support = importlib.import_module('docsupport')
external = importlib.import_module('externallinks')


class Extraction(unittest.TestCase):
    def test_common_markup_and_code_exclusions(self):
        text = '''[balanced](https://example.org/a_(b) "title")
![picture][asset]
[full][target]
[target][]
[target]
[asset]: <https://example.org/image.png>
[target]: https://example.org/reference
<https://example.org/auto>
<img src="https://example.org/html.png" alt="map">
<!-- https://ignored.org -->
`https://ignored.org/inline`
    https://ignored.org/indented
~~~~
https://ignored.org/fenced
~~~
~~~~
'''
        found = support.links(text)
        urls = {x.url for x in found}
        self.assertEqual(urls, {'https://example.org/a_(b)', 'https://example.org/image.png',
                               'https://example.org/reference', 'https://example.org/auto',
                               'https://example.org/html.png'})
        self.assertEqual([x.kind for x in found if x.url.endswith('html.png')], ['image'])
        self.assertEqual(len([x for x in found if x.url.endswith('/reference')]), 3)
        self.assertIsNone(support.visible(text)[1])

    def test_unclosed_and_different_fences(self):
        self.assertEqual(support.visible('hello\n```python\n~~~\n')[1], 2)
        self.assertIsNone(support.visible('````\n```\n````')[1])


class Structure(unittest.TestCase):
    def test_missing_resources_outside_image_folder_and_flat_pages(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'nested').mkdir()
            (root / 'nested' / 'Target.md').write_text('# Target', encoding='utf-8')
            assets = root / 'resources' / 'other'
            assets.mkdir(parents=True)
            (assets / 'photo.JPG').write_bytes(b'photo')
            (assets / 'unused.webp').write_bytes(b'unused')
            (root / 'Page.md').write_text('''[valid](Target)
![photo](resources/other/photo.JPG)
![missing](resources/images/absent.png)
[broken](NoSuchPage)
<!-- ![example](resources/images/not-a-reference.png) -->
''', encoding='utf-8')
            result = docs.scan(root, hashes=True)
            self.assertEqual({d['code'] for d in result['diagnostics']}, {'missing-image', 'missing-wiki-page'})
            images = {x['path']: x for x in result['images']}
            self.assertTrue(images['resources/other/photo.JPG']['exists'])
            self.assertFalse(images['resources/other/photo.JPG']['orphan'])
            self.assertEqual(images['resources/other/photo.JPG']['sha256'], hashlib.sha256(b'photo').hexdigest())
            self.assertTrue(images['resources/other/unused.webp']['orphan'])
            self.assertFalse(images['resources/images/absent.png']['exists'])

    def test_duplicates_tracking_and_tooling_exclusion(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for folder in ('one', 'two', 'skills', 'resources'):
                (root / folder).mkdir()
            for folder in ('one', 'two'):
                (root / folder / 'Same.md').write_text('# same', encoding='utf-8')
            (root / 'skills' / 'not-a-page.md').write_text('[bad](unknown)', encoding='utf-8')
            (root / 'resources' / 'map.png').write_bytes(b'image')
            (root / 'Page.md').write_text('![map](resources/map.png)', encoding='utf-8')
            with patch.object(docs, 'tracked_files', return_value=set()):
                result = docs.scan(root, tracked=True)
            self.assertEqual(result['pages'], 3)
            self.assertEqual({d['code'] for d in result['diagnostics']}, {'ambiguous-wiki-page', 'untracked-image'})

    def test_cli_exit_and_report(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'Page.md').write_text('[bad](unknown)', encoding='utf-8')
            command = [sys.executable, '-B', str(Path(docs.__file__)), 'check', '--root', str(root), '--out', str(root / 'tmp' / 'report.json')]
            run = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(run.returncode, 1, run.stderr)
            self.assertTrue((root / 'tmp' / 'report.json').is_file())


class HTTPChecks(unittest.TestCase):
    def test_targeted_check_keeps_unchecked_inventory(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'Page.md').write_text('[a](https://example.org/a)\n![b](https://example.org/b)', encoding='utf-8')
            output = root / 'tmp' / 'links.json'
            args = ['externallinks.py', '--root', str(root), '--out', str(output), '--check', '--url', 'https://example.org/a']
            with patch.object(sys, 'argv', args), patch.object(external, 'probe', return_value={'status': 'broken', 'http_status': 404}) as probe:
                self.assertEqual(external.main(), 1)
                probe.assert_called_once_with('https://example.org/a', 10)
            report = json.loads(output.read_text(encoding='utf-8'))
            self.assertEqual({r['url']: r['check']['status'] for r in report['links']},
                             {'https://example.org/a': 'broken', 'https://example.org/b': 'unchecked'})

    def test_error_classifications(self):
        for code, status in [(404, 'broken'), (410, 'broken'), (401, 'restricted'),
                             (429, 'temporary'), (503, 'temporary'), (400, 'review')]:
            with self.subTest(code=code), patch('urllib.request.urlopen', side_effect=urllib.error.HTTPError('https://example.org', code, 'error', {}, None)):
                self.assertEqual(external.probe('https://example.org', 1)['status'], status)

    def test_head_fallback_and_redirect_metadata(self):
        class Response:
            status = 200
            url = 'https://example.org/final'
            headers = {'Content-Type': 'image/png'}
            def __enter__(self): return self
            def __exit__(self, *args): pass
        for code in (403, 405, 501):
            with patch('urllib.request.urlopen', side_effect=[urllib.error.HTTPError('https://example.org', code, 'error', {}, None), Response()]) as request:
                result = external.probe('https://example.org/start#fragment', 1)
                self.assertEqual(result['status'], 'reachable')
                self.assertEqual(result['final_url'], 'https://example.org/final')
                self.assertEqual([c.args[0].method for c in request.call_args_list], ['HEAD', 'GET'])
                self.assertEqual(request.call_args_list[0].args[0].full_url, 'https://example.org/start')

    def test_offline_is_unverified(self):
        with patch('urllib.request.urlopen', side_effect=urllib.error.URLError('offline')):
            self.assertEqual(external.probe('https://example.org', 1)['status'], 'unverified')


if __name__ == '__main__':
    unittest.main()
