"""Build the offline-capable site using Python 3. No dependencies required."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
SUBJECTS = {'ds': '数据结构', 'co': '计算机组成原理', 'os': '操作系统', 'net': '计算机网络'}

def build():
    for slug, name in [*SUBJECTS.items(), ('practice', 'practice')]:
        data = json.loads((ROOT / 'data' / (slug + '.json')).read_text(encoding='utf-8'))
        template = (ROOT / 'templates' / (slug + '.html')).read_text(encoding='utf-8')
        marker = '/*DATA*/' if slug == 'practice' else '/*CATALOG*/'
        folder = ROOT / 'site' / (name if slug == 'practice' else name + '知识树')
        folder.mkdir(parents=True, exist_ok=True)
        content = template.replace(marker, json.dumps(data, ensure_ascii=False).replace('</', '<\\/'))
        (folder / 'index.html').write_text(content, encoding='utf-8')
    print('Built 4 knowledge trees and practice page in site/')

if __name__ == '__main__':
    build()
