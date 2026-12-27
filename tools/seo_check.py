#!/usr/bin/env python3
"""Check every indexable page for the problems Bing and Google report.
Run from anywhere:  python3 tools/seo_check.py   (exit code 1 if anything is found)"""
import collections, glob, html, json, os, re, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
bad = collections.defaultdict(list); titles = collections.defaultdict(list); descs = collections.defaultdict(list); n = 0
for f in glob.glob('*.html') + glob.glob('*/*.html') + glob.glob('*/*/*.html'):
    if f.startswith(('tools/', 'assets/', 'node_modules/')): continue
    s = open(f, encoding='utf-8', errors='ignore').read()
    if re.search(r'<meta name="robots" content="[^"]*noindex', s): continue
    n += 1
    m = re.search(r'<title>(.*?)</title>', s, re.S); t = html.unescape(m.group(1)).strip() if m else ''
    m = re.search(r'<meta name="description" content="([^"]*)"', s); d = html.unescape(m.group(1)) if m else ''
    titles[t].append(f); descs[d].append(f)
    if not 5 <= len(t) <= 70: bad['title length'].append(f)
    if not 25 <= len(d) <= 160: bad['description length'].append(f)
    h = len(re.findall(r'<h1[\s>]', s))
    if h == 0: bad['no h1'].append(f)
    if h > 1: bad['more than one h1'].append(f)
    if 'rel="canonical"' not in s: bad['no canonical'].append(f)
    if not re.search(r'<html[^>]*\slang=', s): bad['no lang'].append(f)
    if any(not re.search(r'\salt="[^"]+"', i) for i in re.findall(r'<img\b[^>]*>', re.sub(r'<script.*?</script>', '', s, flags=re.S))): bad['image without alt text'].append(f)
    for b in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', s, re.S):
        try: json.loads(b)
        except ValueError: bad['broken JSON-LD'].append(f)
for name, x in (('duplicate title', titles), ('duplicate description', descs)):
    for v in x.values():
        if len(v) > 1: bad[name] += v
print(n, 'pages checked')
for k, v in sorted(bad.items(), key=lambda x: -len(x[1])): print(f'{len(v):5}  {k}: {", ".join(sorted(v)[:4])}')
sys.exit(bool(bad))
