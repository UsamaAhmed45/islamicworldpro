#!/usr/bin/env python3
"""Build /feed.xml (RSS 2.0) from the blog articles, newest first. Run by tools/daily/publish.py."""
import glob, html, json, os, re, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
BASE = 'https://islamicworldpro.com'
items = []
for f in glob.glob('blog/*.html'):
    s = open(f, encoding='utf-8').read()
    art = None
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try: d = json.loads(m)
        except Exception: continue
        if d.get('@type') in ('Article', 'BlogPosting'): art = d
    if not art or not art.get('datePublished'): continue
    slug = os.path.basename(f)[:-5]
    items.append((art['datePublished'], art.get('headline', slug), art.get('description', ''), f'{BASE}/blog/{slug}'))
items.sort(reverse=True)
def rfc(d): return datetime.datetime.fromisoformat(d[:10]).strftime('%a, %d %b %Y 06:00:00 +0300')
E = lambda x: html.escape(html.unescape(x), quote=False)
out = ['<?xml version="1.0" encoding="UTF-8"?>', '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">', '<channel>',
       '<title>Islamic World Pro – Islamic Guides</title>', f'<link>{BASE}/blog</link>',
       f'<atom:link href="{BASE}/feed.xml" rel="self" type="application/rss+xml"/>',
       '<description>Referenced guides on the Qur\'an, prayer, duas, Ramadan and daily Islamic practice.</description>',
       '<language>en</language>', f'<lastBuildDate>{rfc(items[0][0]) if items else ""}</lastBuildDate>']
for d, t, desc, url in items[:40]:
    out.append(f'<item><title>{E(t)}</title><link>{url}</link><guid isPermaLink="true">{url}</guid><pubDate>{rfc(d)}</pubDate><description>{E(desc)}</description></item>')
out += ['</channel>', '</rss>']
open('feed.xml', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('feed.xml', len(items[:40]), 'items')
