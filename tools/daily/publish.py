#!/usr/bin/env python3
"""Publish one daily article.

    python3 tools/daily/publish.py tools/daily/articles/01-ayatul-kursi.json [--date 2026-12-05]

The JSON holds: slug, tag, title, seo_title, desc, keywords, minutes, lead,
body (HTML), faq ([[q, a], ...]) and optional icon (SVG inner markup).
It writes /blog/<slug>.html from the site's guide template (Article,
Breadcrumb and FAQ schema included), adds the card to the top of the
"Latest articles" block on /blog and to the homepage guides, appends a
line to llms.txt and rebuilds the sitemaps. Safe to re-run."""
import datetime, html, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT); sys.path.insert(0, 'tools')
import build_articles as B

ICON = '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>'


def main():
    src = sys.argv[1]
    date = sys.argv[sys.argv.index('--date') + 1] if '--date' in sys.argv else datetime.date.today().isoformat()
    a = json.load(open(src, encoding='utf-8'))
    a.setdefault('icon', ICON)
    a['faq'] = [tuple(x) for x in a['faq']]
    B.DATE = date
    human = datetime.date.fromisoformat(date).strftime('%-d %B %Y')
    page = B.page(a).replace('29 September 2026', human)
    open(f'blog/{a["slug"]}.html', 'w', encoding='utf-8').write(page)

    card = B.card(a, 'blog-card reveal')
    # /blog: "Latest articles" block, newest first
    s = open('blog.html', encoding='utf-8').read()
    s = re.sub(r'<a href="/blog/%s" class="blog-card reveal" data-iwp-article>.*?</a>' % re.escape(a['slug']), '', s, flags=re.S)
    if '<!-- iwp:latest -->' not in s:
        block = ('<!-- iwp:latest -->\n<section class="section-light" style="padding-bottom:0;">\n  <div class="container">\n'
                 '    <div class="section-head"><span class="eyebrow" style="justify-content:center;">New every day</span><h2>Latest articles</h2>'
                 '<p>Fresh, referenced guides on the Qur\'an, prayer, duas and daily Islamic practice.</p></div>\n'
                 '    <div class="blog-grid" id="latestGrid"></div>\n  </div>\n</section>\n<!-- /iwp:latest -->\n')
        s = s.replace('<!-- iwp:app-guides -->', block + '<!-- iwp:app-guides -->', 1)
    s = s.replace('<div class="blog-grid" id="latestGrid">', '<div class="blog-grid" id="latestGrid">' + card, 1)
    def add(m):
        j = json.loads(m.group(1))
        if j.get('@type') == 'CollectionPage':
            url = f"{B.BASE}/blog/{a['slug']}"
            parts = [p for p in j.get('hasPart', []) if p.get('url') != url]
            j['hasPart'] = [{"@type": "Article", "headline": a['title'], "url": url, "datePublished": date}] + parts
            return '<script type="application/ld+json">' + json.dumps(j, ensure_ascii=False) + '</script>'
        return m.group(0)
    s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', add, s, flags=re.S)
    open('blog.html', 'w', encoding='utf-8').write(s)

    # Homepage: newest article first in the guides grid (keeps 3)
    s = open('index.html', encoding='utf-8').read()
    i = s.index('<!-- iwp:home-guides -->'); j = s.index('<div class="blog-grid">', i) + len('<div class="blog-grid">')
    k = s.index('</div>\n    <p style="text-align:center;margin-top:30px;"><a href="/blog"', j)
    cards = re.findall(r'<a href="/blog/.*?</a>', s[j:k], flags=re.S)
    cards = [c for c in cards if f'/blog/{a["slug"]}"' not in c]
    s = s[:j] + B.card(a, 'blog-card') + ''.join(cards[:2]) + s[k:]
    open('index.html', 'w', encoding='utf-8').write(s)

    # llms.txt
    s = open('llms.txt', encoding='utf-8').read()
    line = f'- [{a["title"]}](https://islamicworldpro.com/blog/{a["slug"]}): {a["desc"]}'
    if f'/blog/{a["slug"]})' not in s:
        if '## Daily articles' not in s:
            s = s.rstrip() + '\n\n## Daily articles\n'
        s = s.rstrip() + '\n' + line + '\n'
        open('llms.txt', 'w', encoding='utf-8').write(s)

    subprocess.run([sys.executable, 'tools/build_sitemap.py'], check=True)
    subprocess.run([sys.executable, 'tools/build_feed.py'], check=True)
    print('published', a['slug'], date)


if __name__ == '__main__':
    main()
