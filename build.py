"""Build index.html from template.html and data/alin-data.json.

    python build.py

The page is one self-contained file: the data are embedded where the
template says __DATA__, and the only other files it loads are the fonts.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
template = (ROOT / 'template.html').read_text(encoding='utf-8')
data = (ROOT / 'data' / 'alin-data.json').read_text(encoding='utf-8')
assert template.count('__DATA__') == 1
(ROOT / 'index.html').write_text(template.replace('__DATA__', data), encoding='utf-8')
print('index.html written')
