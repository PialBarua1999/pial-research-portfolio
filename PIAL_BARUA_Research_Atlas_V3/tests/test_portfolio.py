"""Tests that the public research portfolio remains coherent after edits."""
from pathlib import Path
from html.parser import HTMLParser
import json
import unittest

ROOT = Path(__file__).resolve().parents[1]

class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=set()
        self.duplicates=[]
        self.fragments=[]
        self.assets=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if 'id' in a:
            if a['id'] in self.ids:self.duplicates.append(a['id'])
            self.ids.add(a['id'])
        if tag == 'a' and a.get('href','').startswith('#'):
            self.fragments.append(a['href'][1:])
        if tag in ('img', 'script') and a.get('src','').startswith(('assets/','scripts/')):
            self.assets.append(a['src'])

class TestWebsite(unittest.TestCase):
    def test_local_links_and_assets(self):
        p=PageParser();p.feed((ROOT/'index.html').read_text(encoding='utf-8'))
        self.assertFalse(p.duplicates, f'Duplicate ids: {p.duplicates}')
        for f in p.fragments:
            if f:self.assertIn(f,p.ids, f'Broken navigation link #{f}')
        for src in p.assets:
            self.assertTrue((ROOT/src).is_file(), src)
    def test_research_content_has_evidence_boundaries(self):
        s=(ROOT/'content.js').read_text(encoding='utf-8')
        for field in ('goal:', 'method:', 'novelty:', 'findings:', 'limits:', 'future:'):
            self.assertGreaterEqual(s.count(field),6,field)
        for slug in ('PACE-GPU', 'GeoFIS-FL', 'Brain MRI + XAI', 'Pedagogical Triad'):
            self.assertIn(slug,s)
    def test_repo_snapshot(self):
        d=json.loads((ROOT/'data/github-repos.json').read_text(encoding='utf-8'))
        self.assertTrue(d.get('repos'))
        for r in d['repos']:
            self.assertTrue(r['html_url'].startswith('https://github.com/PialBarua1999/'))
            self.assertFalse(r.get('private'))

if __name__=='__main__':unittest.main()
