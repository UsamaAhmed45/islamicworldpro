#!/usr/bin/env python3
"""Add "explained in our guides" and topic links to Sahih al-Bukhari pages.
Re-run after new pages cite a Bukhari hadith:  python3 tools/hadith_related.py  (idempotent)"""
import re,glob,os,html,collections
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
L={'/blog/how-to-perform-wudu':'How to perform wudu','/namaz':'Namaz guide','/blog/how-to-pray-salah':'How to pray salah','/prayer-times':'Prayer times today','/azan-alarm':'Azan alarm',
'/ramadan':'Ramadan 2027','/duas/dua-e-qunoot':'Dua e Qunoot','/duas/dua-for-rain':'Dua for rain','/azkar/wind-and-rain':'Wind & rain azkar','/blog/tahajjud-prayer-guide':'Tahajjud guide',
'/azkar/janaza-prayer':'Namaz e Janaza','/duas/dua-for-the-deceased':'Dua for the deceased','/blog/how-to-calculate-zakat':'How to calculate zakat','/hajj-umrah':'Hajj & Umrah guide',
'/azkar/hajj-and-umrah':'Hajj & Umrah duas','/blog/ramadan-fasting-rules':'Ramadan fasting rules','/duas/sehri-iftar-dua':'Sehri & Iftar dua','/blog/ramadan-2027-start-date':'When Ramadan 2027 starts',
'/laylatul-qadr':'Laylatul Qadr','/quran':'Read the Qur\'an','/blog/ayatul-kursi':'Ayatul Kursi','/duas/dua-before-eating':'Dua before eating','/duas/dua-for-healing':'Dua for healing',
'/azkar/shifa-and-healing':'Shifa azkar','/duas':'Duas','/azkar':'Daily azkar','/azkar/morning-azkar':'Morning azkar','/duas/dua-for-forgiveness':'Dua for forgiveness',
'/duas/dua-for-marriage':'Dua for marriage','/duas/rabbi-zidni-ilma':'Rabbi zidni ilma','/duas/dua-for-knowledge':'Dua for knowledge','/99-names-of-allah':'99 Names of Allah',
'/duas/dua-of-yunus':'Dua Yunus','/azkar/home-and-family':'Home & family azkar','/azkar/after-salah':'Azkar after salah','/islamic-date-today':'Islamic date today','/tasbih':'Online tasbih'}
B={4:['/blog/how-to-perform-wudu','/namaz'],5:['/blog/how-to-perform-wudu'],6:['/blog/how-to-perform-wudu'],7:['/blog/how-to-perform-wudu'],
8:['/namaz','/blog/how-to-pray-salah','/prayer-times'],9:['/prayer-times','/namaz','/azan-alarm'],10:['/azan-alarm','/namaz','/prayer-times'],11:['/namaz','/prayer-times'],
12:['/namaz'],13:['/ramadan','/islamic-date-today'],14:['/duas/dua-e-qunoot','/namaz'],15:['/duas/dua-for-rain','/azkar/wind-and-rain'],16:['/namaz'],17:['/quran'],
18:['/namaz','/azkar/on-the-journey'],19:['/blog/tahajjud-prayer-guide','/namaz'],20:['/hajj-umrah'],21:['/namaz','/blog/how-to-pray-salah'],22:['/namaz','/blog/how-to-pray-salah'],
23:['/azkar/janaza-prayer','/duas/dua-for-the-deceased'],24:['/blog/how-to-calculate-zakat'],25:['/hajj-umrah','/azkar/hajj-and-umrah'],26:['/hajj-umrah','/azkar/hajj-and-umrah'],
27:['/hajj-umrah'],28:['/hajj-umrah'],29:['/hajj-umrah'],30:['/ramadan','/blog/ramadan-fasting-rules','/duas/sehri-iftar-dua','/blog/ramadan-2027-start-date'],
31:['/ramadan','/laylatul-qadr'],32:['/laylatul-qadr','/ramadan'],33:['/laylatul-qadr','/ramadan'],60:['/duas','/duas/dua-of-yunus'],65:['/quran'],66:['/quran','/blog/ayatul-kursi'],
67:['/duas/dua-for-marriage'],69:['/azkar/home-and-family'],70:['/duas/dua-before-eating'],75:['/duas/dua-for-healing','/azkar/shifa-and-healing'],76:['/duas/dua-for-healing','/azkar/shifa-and-healing'],
80:['/duas','/azkar','/azkar/morning-azkar','/tasbih'],81:['/duas/dua-for-forgiveness','/azkar'],3:['/duas/rabbi-zidni-ilma','/duas/dua-for-knowledge'],97:['/99-names-of-allah']}
L['/azkar/on-the-journey']='Travel azkar'
ex=lambda p: os.path.isfile(p.strip('/')+'.html')
for p in L: assert ex(p),p
# reverse index of citations
idx=collections.defaultdict(set)
pages=[f for f in glob.glob('*.html')+glob.glob('blog/*.html')+glob.glob('duas/*.html')+glob.glob('azkar/*.html') if not re.search(r'admin|404|site-map',f)]
def label(f):
    s=open(f,errors='ignore').read(); m=re.search(r'<h1[^>]*>(.*?)</h1>',s,re.S)
    t=html.unescape(re.sub('<[^>]+>','',m.group(1))).strip() if m else f
    return re.split(r'\s[–—]\s|:\s|\s\(',t)[0][:80]
labels={}
for f in pages:
    s=open(f,errors='ignore').read()
    for n in set(re.findall(r'(?:Sahih al-Bukhari|Bukhari) (\d{1,4})\b',s)): idx[int(n)].add(f)
n_ch=0
for f in glob.glob('hadith/sahih-bukhari/*.html'):
    m=re.fullmatch(r'hadith/sahih-bukhari/(\d+)\.html',f)
    if not m: continue
    num=int(m.group(1)); s=open(f,encoding='utf-8').read(); o=s
    s=re.sub(r'<!-- iwp:hd-related -->.*?<!-- /iwp:hd-related -->\n?','',s,flags=re.S)
    bm=re.search(r'Book (\d+): ',s); book=int(bm.group(1)) if bm else 0
    cited=sorted(idx.get(num,()))
    rel=[p for p in B.get(book,[]) if '/'+p.strip('/') not in ['/'+c[:-5] for c in cited]]
    if not cited and not rel:
        if s!=o: open(f,'w',encoding='utf-8').write(s)
        continue
    a='<!-- iwp:hd-related --><div class="hd-related" style="margin:22px 0;padding:16px 18px;border-radius:16px;border:1px solid rgba(11,61,42,.14);background:rgba(11,61,42,.03);">'
    if cited:
        for c in cited: labels.setdefault(c,label(c))
        a+='<p style="margin:0 0 8px;"><strong>This hadith is explained in:</strong> '+' · '.join(f'<a href="/{c[:-5]}">{html.escape(labels[c])}</a>' for c in cited)+'</p>'
    if rel:
        a+='<p style="margin:0;"><strong>Related on Islamic World Pro:</strong> '+' · '.join(f'<a href="{p}">{html.escape(L[p])}</a>' for p in rel)+'</p>'
    a+='</div><!-- /iwp:hd-related -->\n'
    k=s.find('<div class="hd-cta">')
    if k<0: continue
    s=s[:k]+a+s[k:]
    if s!=o: open(f,'w',encoding='utf-8').write(s); n_ch+=1
print('changed',n_ch,'cited',len(idx))
