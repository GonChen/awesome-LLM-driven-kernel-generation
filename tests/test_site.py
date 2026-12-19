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
            self.assertEqual(expected, observed - {Path('CNAME'), Path('talks/kernel-to-inference/index.html'),
                                                    Path('zh/tensorlean/index.html')})
            for path in expected:
                self.assertEqual((out/path).read_bytes(), (ROOT/'docs'/path).read_bytes(), path)

    def test_tensorlean_chinese_guide(self):
        page = Page(ROOT/'docs/zh/tensorlean/index.html')
        self.assertTrue({'overview', 'method', 'results', 'limits', 'practice'} <= page.ids)
        self.assertIn('https://tensorlean.ai/', page.external)
        self.assertIn('https://arxiv.org/html/2612.05654v1', page.external)
        for link in page.local:
            if link.fragment:
                self.assertIn(link.fragment, page.ids)
        homepage = Page(ROOT/'docs/index.html')
        self.assertTrue(any(url.path == 'zh/tensorlean/' for url in homepage.local))

    def test_evoinf_community_and_related_projects(self):
        docs = ROOT/'docs'
        projects = {'evokernel', 'evoinfer', 'evoengine', 'apxinf'}
        homepage = Page(docs/'index.html')
        self.assertNotIn('note-evoinf', homepage.ids)
        for slug in projects:
            self.assertIn(f'note-{slug}', homepage.ids)
            detail = Page(docs/'works'/slug/'index.html')
            self.assertTrue({f'../{peer}/' for peer in projects - {slug}}
                            <= {link.path for link in detail.local})
            self.assertIn('../../marks/infinigence.png', {link.path for link in detail.local})
        engine = Page(docs/'works/evoengine/index.html')
        self.assertIn('https://arxiv.org/html/2611.37129v1', engine.external)

    def test_standalone_talk_has_unique_slides_and_valid_anchors(self):
        talk = ROOT/'docs/talks/kernel-to-inference/index.html'

        class Talk(Page):
            def __init__(self, path):
                self.slides = []
                self.dependencies = []
                super().__init__(path)

            def handle_starttag(self, tag, attrs):
                values = dict(attrs)
                if tag == 'section' and 'page' in values.get('class', '').split():
                    self.slides.append(values['id'])
                if tag in ('script', 'link') and ('src' in values or 'href' in values):
                    self.dependencies.append(values)
                super().handle_starttag(tag, attrs)

        doc = Talk(talk)
        self.assertEqual(len(doc.slides), 17)
        self.assertEqual(len(set(doc.slides)), len(doc.slides))
        self.assertEqual(doc.slides[0], 'cover')
        self.assertEqual(doc.slides[-1], 'references')
        self.assertFalse(doc.dependencies, "Deck must open without external assets")
        self.assertGreaterEqual(len(doc.external), 15)
        for url in doc.local:
            if url.fragment:
                self.assertIn(url.fragment, doc.ids)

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
