"""Static reader regression checks; never submit emails."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import unittest
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]

class Elements(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.elements = []
        self.feed(text)
    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))

class ReaderTests(unittest.TestCase):
    def setUp(self):
        self.text = (ROOT / 'index.html').read_text(encoding='utf-8')
        self.elements = Elements(self.text).elements
    def test_reproducible(self):
        before = (ROOT / 'index.html').read_bytes()
        subprocess.run([sys.executable, str(ROOT/'tools/render.py')], check=True)
        self.assertEqual(before, (ROOT/'index.html').read_bytes())
    def test_artwork(self):
        rows = json.loads((ROOT/'assets/manifest.json').read_text())
        images = [a for t,a in self.elements if t=='img' and a['src'].startswith('assets/')]
        self.assertEqual(len(images), 23)
        for row, img in zip(rows, images):
            self.assertEqual(hashlib.sha256((ROOT/row['asset']).read_bytes()).hexdigest(), row['sha256'])
            self.assertEqual(img['src'], row['asset']+'?v='+row['sha256'][:12])
            self.assertEqual((img['width'],img['height']), (str(row['width']),str(row['height'])))
    def test_illustrator_referral_before_reading(self):
        header = self.text.split('</header>')[0]
        self.assertIn('Know an illustrator? We’re looking for one.', header)
        link = '<a href="#illustrator">More information below ↓</a>'
        self.assertIn(link, header)
        self.assertLess(header.index(link), header.index('class="begin"'))
    def test_illustrator_invitation(self):
        links = [a for t,a in self.elements if t == 'a' and a.get('class') == 'portfolio-link']
        self.assertEqual(len(links), 1)
        self.assertEqual(links[0]['href'], 'mailto:jeromebell@gmail.com?subject=Commonwealth%20-%20Illustrator%20inquiry')
        self.assertLess(self.text.index('</main>'), self.text.index('id="illustrator"'))
        self.assertLess(self.text.index('id="illustrator"'), self.text.index('id="stay-connected"'))
        self.assertIn('Looking for an illustrator', self.text)
        self.assertNotIn('onclick', self.text)
        self.assertNotIn('Local design draft', self.text)
    def test_signup(self):
        forms=[a for t,a in self.elements if t=='form']
        self.assertEqual(len(forms),1)
        self.assertEqual(forms[0]['action'],'https://gmail.us9.list-manage.com/subscribe/post?u=9b210412efc60ff70db5f038d&id=5e39d3b3a8&f_id=007858e1f0')
        self.assertEqual(forms[0]['method'],'post')
        inputs={a.get('name'):a for t,a in self.elements if t=='input'}
        self.assertEqual(inputs['EMAIL']['type'],'email')
        self.assertIn('required',inputs['EMAIL'])
        self.assertEqual(inputs['tags']['value'],'2611732')
        self.assertEqual(inputs['b_9b210412efc60ff70db5f038d_5e39d3b3a8']['value'],'')
    def test_links_and_no_preview_artifacts(self):
        links=[a for t,a in self.elements if t=='a']
        self.assertTrue(any(a.get('href')=='https://discord.gg/MxVrgFTzH' and a.get('target')=='_blank' for a in links))
        self.assertFalse(any(t=='script' for t,a in self.elements))
        self.assertNotIn('Local preview',self.text)
        self.assertNotIn('preview-nav',self.text)
        self.assertIn('margin-top:36px',(ROOT/'style.css').read_text())

if __name__=='__main__':
    unittest.main()
