#!/usr/bin/env python3
"""Build every section page from the shared source in src/.

Styles live in css/app.css, linked by every page (edit it directly, no build needed).
Edit src/app-core.js, src/app-extra.js or src/page.html, then run:
    python3 build.py
Each page gets the code copied inside it and links the shared stylesheet.
"""
import os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, 'src')
read = lambda n: open(os.path.join(SRC, n), encoding='utf-8').read()

core, extra, shell = read('app-core.js'), read('app-extra.js'), read('page.html')
for name, text in (('app-core.js', core), ('app-extra.js', extra)):
    assert '</script' not in text, name + ' contains </script'

routes = re.search(r'const ROUTES=(\[.*?\]);', core).group(1)
routes = re.findall(r'"(\w+)"', routes)
titles = dict(re.findall(r'^(\w+)\s*=\s*(.+)$', read('titles.txt'), re.M))

for r in routes:
    t = titles.get(r, '')
    html = (shell.replace('{{TITLE}}', (t + ' · ' if t and r != 'home' else '') + 'Staffing Billing Desk')
                 .replace('{{CORE}}', core).replace('{{EXTRA}}', extra))
    open(os.path.join(ROOT, 'index.html' if r == 'home' else r + '.html'), 'w', encoding='utf-8').write(html)
print(f'Built {len(routes)} pages')
