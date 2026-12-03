"""Validate generated pages, links, data and JavaScript before publication."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit
import json, re, subprocess, tempfile

ROOT=Path(__file__).resolve().parent
class Links(HTMLParser):
    def __init__(self):
        super().__init__();self.paths=[]
    def handle_starttag(self,tag,attrs):
        for k,v in attrs:
            if k in ('href','src') and v and not v.startswith('#') and not urlsplit(v).scheme:
                self.paths.append(unquote(urlsplit(v).path))

for page in (ROOT/'site').rglob('*.html'):
    text=page.read_text(encoding='utf-8')
    assert '/*CATALOG*/' not in text and '/*DATA*/' not in text, page
    p=Links();p.feed(text)
    for link in p.paths:
        assert (page.parent/link).exists(), (page,link)
    for script in re.findall(r'<script>(.*?)</script>',text,re.S):
        with tempfile.TemporaryDirectory() as tmp:
            js=Path(tmp)/'check.js';js.write_text(script,encoding='utf-8')
            subprocess.run(['node','--check',str(js)],check=True)
data=json.loads((ROOT/'data/practice.json').read_text(encoding='utf-8'))
for subject in data:
    ids=set()
    for unit in subject['units']:
        for q in unit['questions']:
            assert q['id'] not in ids
            ids.add(q['id'])
            for field in ('question','answer','explanation'):
                assert q[field], (q['id'],field)
for file in ROOT.rglob('*'):
    if not file.is_file() or '.git' in file.parts:continue
    assert file.suffix.lower() not in {'.pdf','.jpg','.jpeg','.png','.webp'}, file
    if file.suffix in {'.html','.json','.txt'}:
        content=file.read_text(encoding='utf-8')
        assert 'z-library.sk' not in content and 'C:\\Users\\' not in content, file
print('PASS: links, JavaScript, example data, and public file boundary')
