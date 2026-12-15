from html.parser import HTMLParser
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.local = []
        self.ids = set()
        self.descriptions = []
        self.external = set()
        self.feed(path.read_text(encoding='utf-8'))

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if 'id' in values:
            self.ids.add(values['id'])
        if 'aria-describedby' in values:
            self.descriptions.extend(values['aria-describedby'].split())
        for key in ('src', 'href'):
            if key in values:
                url = urlsplit(values[key])
                if not url.scheme:
                    self.local.append(url)
                elif tag == 'a' and url.netloc:
                    self.external.add(values[key])


class WebLandscapeTests(unittest.TestCase):
    def test_site_is_reproducible(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp)
            subprocess.run([sys.executable, 'scripts/render_site.py', '--output', out],
                           cwd=ROOT, check=True)
            expected = {p.relative_to(out) for p in out.rglob('*') if p.is_file()}
            observed = {p.relative_to(ROOT/'docs') for p in (ROOT/'docs').rglob('*') if p.is_file()}
            self.assertEqual(expected, observed - {Path('CNAME')})
            for path in expected:
                self.assertEqual((out/path).read_bytes(), (ROOT/'docs'/path).read_bytes(), path)

    def test_every_work_has_link_summary_detail_and_references(self):
        docs = ROOT/'docs'
        main = Page(docs/'index.html')
        pages = set((docs/'works').glob('*/index.html'))
        self.assertEqual(len(pages), len(main.descriptions))
        self.assertTrue(set(main.descriptions) <= main.ids)
        self.assertEqual(len(main.descriptions), len(set(main.descriptions)))
        self.assertEqual(pages, {docs/url.path/'index.html' for url in main.local
                                 if url.path.startswith('works/')})
        for path in pages | {docs/'index.html'}:
            page = Page(path)
            for url in page.local:
                target = path.parent/url.path if url.path else path
                if target.is_dir():
                    target = target/'index.html'
                self.assertTrue(target.is_file(), (path, url))
                if url.fragment:
                    self.assertIn(url.fragment, Page(target).ids, (path, url))
            if path in pages:
                self.assertGreater(len(page.external), 3, path)


if __name__ == '__main__':
    unittest.main()
