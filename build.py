"""Build Alin from template.html and data/alin-data.json.

    python build.py

index.html is one self-contained file: the data are embedded where the
template says __DATA__, and the headline figures and the guide's numbers are
written into its HTML, so readers without JavaScript see them too.
tools/plain.py also writes the parts that need no JavaScript at all: the
plain tables (values.html, one page per anion, values-radii.html),
data/recommended.csv and llms.txt.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'tools'))
import json
import plain

template = (ROOT / 'template.html').read_text(encoding='utf-8')
data = (ROOT / 'data' / 'alin-data.json').read_text(encoding='utf-8')
assert template.count('__DATA__') == 1
import flags
flags.build()
page = plain.fill(template, json.loads(data))
fdata = (ROOT / 'data' / 'alin-flags.json').read_text(encoding='utf-8')
assert page.count('__FLAGS__') == 1
(ROOT / 'index.html').write_text(page.replace('__DATA__', data).replace('__FLAGS__', fdata), encoding='utf-8')
n = plain.write(ROOT, template, data)
print(f'index.html, the plain tables ({n} rows), data/recommended.csv and llms.txt written')
