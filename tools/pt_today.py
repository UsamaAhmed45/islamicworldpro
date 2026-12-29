#!/usr/bin/env python3
"""Add (or refresh) the "namaz time today" quick box on every /prayer-times/<city> page.

The box is plain HTML, so search engines and slow phones see real times at once.
It is filled from the page's own 2026-2027 timetable (same default method), and a
tiny script moves it to the visitor's current date from that same table.
Also adds two city FAQs (Maghrib, Isha; plus a Roman Urdu or Arabic one where it fits),
visible and in FAQPage schema, and sets WebPage dateModified.

Idempotent: re-run any day to refresh the pre-filled date:  python3 tools/pt_today.py
"""
import glob, html, json, re, sys
from datetime import datetime, date
from zoneinfo import ZoneInfo

TODAY = sys.argv[1] if len(sys.argv) > 1 else date.today().isoformat()

UR_CC = {"PK", "IN"}
AR_CC = {"SA", "AE", "QA", "KW", "BH", "OM", "YE", "JO", "IQ", "SY", "LB", "PS", "EG", "LY",
         "TN", "DZ", "MA", "SD", "MR", "DJ", "SO"}
NAMES = {
    "ur": ["فجر", "طلوعِ آفتاب", "ظہر", "عصر", "مغرب", "عشاء"],
    "ar": ["الفجر", "الشروق", "الظهر", "العصر", "المغرب", "العشاء"],
    "bn": ["ফজর", "সূর্যোদয়", "যোহর", "আসর", "মাগরিব", "এশা"],
    "tr": ["İmsak", "Güneş", "Öğle", "İkindi", "Akşam", "Yatsı"],
    "id": ["Subuh", "Terbit", "Zuhur", "Asar", "Magrib", "Isya"],
    "ms": ["Subuh", "Syuruk", "Zohor", "Asar", "Maghrib", "Isyak"],
    "fa": ["صبح", "طلوع آفتاب", "ظهر", "عصر", "مغرب", "عشا"],
}
LANG_BY_CC = {"BD": "bn", "TR": "tr", "ID": "id", "MY": "ms", "BN": "ms", "SG": "ms", "IR": "fa", "AF": "fa"}
for c in UR_CC: LANG_BY_CC[c] = "ur"
for c in AR_CC: LANG_BY_CC[c] = "ar"

CITY_UR = {"lahore": "لاہور", "karachi": "کراچی", "islamabad": "اسلام آباد", "multan": "ملتان",
           "faisalabad": "فیصل آباد", "peshawar": "پشاور", "mumbai": "ممبئی", "new-delhi": "نئی دہلی",
           "hyderabad-in": "حیدرآباد", "kolkata": "کولکتہ", "lucknow": "لکھنؤ", "bengaluru": "بنگلور"}
CITY_AR = {"riyadh": "الرياض", "mecca": "مكة المكرمة", "medina": "المدينة المنورة", "jeddah": "جدة",
           "dubai": "دبي", "abu-dhabi": "أبوظبي", "sharjah": "الشارقة", "doha": "الدوحة",
           "kuwait-city": "الكويت", "manama": "المنامة", "muscat": "مسقط", "sanaa": "صنعاء",
           "amman": "عمّان", "baghdad": "بغداد", "damascus": "دمشق", "beirut": "بيروت",
           "jerusalem": "القدس", "gaza": "غزة", "cairo": "القاهرة", "alexandria": "الإسكندرية",
           "tripoli": "طرابلس", "tunis": "تونس", "algiers": "الجزائر", "rabat": "الرباط",
           "casablanca": "الدار البيضاء", "khartoum": "الخرطوم", "nouakchott": "نواكشوط",
           "djibouti": "جيبوتي", "mogadishu": "مقديشو"}
CITY_BN = {"dhaka": "ঢাকা", "chittagong": "চট্টগ্রাম"}

UR_PART = ["صبح", "صبح", "دوپہر", "سہ پہر", "شام", "رات"]

CSS = ('<style>.ptq{margin:0 0 28px;padding:18px 18px 14px;border-radius:20px;background:#fff;border:1px solid #e3ece6;'
       'box-shadow:0 8px 24px rgba(11,61,42,.06)}.ptq h2{font-size:1.2rem;margin:0 0 2px;color:#0b3d2a}'
       '.ptq .ptq-nat{display:block;font-size:1.05rem;color:#3d4a43;margin-top:4px}.ptq-date{margin:0 0 12px;color:#5b6a61;font-size:.92rem}'
       '.ptq ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:8px}'
       '.ptq li{padding:10px 6px;border-radius:14px;background:#f5f9f6;text-align:center;min-width:0}'
       '.ptq li b{display:block;font-size:.86rem;color:#0b3d2a}.ptq li small{display:block;font-size:.8rem;color:#5b6a61;min-height:1.2em}'
       '.ptq li span{display:block;font-weight:800;font-size:1.02rem;color:#0b3d2a;margin-top:2px;white-space:nowrap}'
       '.ptq li.sun span{font-weight:600;color:#5b6a61}.ptq-line{margin:12px 0 0;line-height:2;color:#3d4a43}'
       '.ptq-foot{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:12px 0 0;font-size:.85rem;color:#5b6a61}'
       '.ptq-foot a,.ptq-foot button{font:inherit;font-weight:700;padding:7px 12px;border-radius:999px;border:1px solid #cfe0d5;'
       'background:#fff;color:#0b3d2a;cursor:pointer;text-decoration:none}'
       '@media(max-width:700px){.ptq ul{grid-template-columns:repeat(3,minmax(0,1fr))}}'
       'html[data-theme="night"] body:not(#x) .ptq{background:#0f2219;border-color:rgba(201,150,46,.35)}'
       'html[data-theme="night"] body:not(#x) .ptq li{background:#132b20}'
       'html[data-theme="night"] body:not(#x) .ptq :is(h2,li b,li span){color:#f3ead2}'
       'html[data-theme="night"] body:not(#x) .ptq :is(.ptq-date,.ptq-nat,.ptq-line,li small,.ptq-foot){color:#cfc6ad}'
       'html[data-theme="night"] body:not(#x) .ptq-foot :is(a,button){background:#132b20;color:#f3ead2;border-color:rgba(201,150,46,.35)}</style>')

JS = r'''<script>(function(){try{var b=document.getElementById("ptToday");if(!b)return;var tz=b.getAttribute("data-tz"),p={};new Intl.DateTimeFormat("en-US",{timeZone:tz,year:"numeric",month:"numeric",day:"numeric"}).formatToParts(new Date()).forEach(function(x){p[x.type]=x.value});var row=document.querySelector('#pty-'+p.year+'-'+p.month+' [data-d="'+p.day+'"]');var sp=b.querySelectorAll("[data-i]");if(row){var td=row.querySelectorAll("td");for(var i=0;i<sp.length;i++){var c=td[+sp[i].getAttribute("data-i")+1];if(c)sp[i].textContent=c.textContent;}var dt=new Date(Date.UTC(+p.year,+p.month-1,+p.day,12));document.getElementById("ptqDate").textContent=dt.toLocaleDateString("en-GB",{weekday:"long",day:"numeric",month:"long",year:"numeric",timeZone:"UTC"});b.querySelectorAll("[data-t]").forEach(function(e){var c=td[+e.getAttribute("data-t")+1];if(c)e.textContent=c.textContent.replace(/ ?[AP]M/,"");});}var city=b.getAttribute("data-city"),lab=["Fajr","Sunrise","Dhuhr","Asr","Maghrib","Isha"],t=city+" prayer times today ("+document.getElementById("ptqDate").textContent+"):\n";for(var j=0;j<sp.length;j++){if(j!==1)t+=lab[j]+" "+sp[j].textContent+"\n";}t+="Approximate, calculated times. Full timetable: "+location.origin+location.pathname;var w=document.getElementById("ptqWa");if(w)w.href="https://wa.me/?text="+encodeURIComponent(t);var cp=document.getElementById("ptqCopy");if(cp)cp.addEventListener("click",function(){try{navigator.clipboard.writeText(t).then(function(){cp.textContent="Copied ✓";});}catch(e){}});}catch(e){}})();</script>'''


def fmt_date(d):
    return d.strftime("%A ") + str(d.day) + d.strftime(" %B %Y")


def strip_ampm(t):
    return re.sub(r" ?[AP]M", "", t)


def year_range(s, col):
    vals = []
    for m in range(1, 13):
        blk = re.search(r'<details id="pty-2027-%d">(.*?)</details>' % m, s, re.S)
        if not blk:
            continue
        for d, tds in re.findall(r'<tr data-d="(\d+)">(.*?)</tr>', blk.group(1), re.S):
            cells = re.findall(r"<td>(.*?)</td>", tds)
            t = cells[col + 1]
            hh, mm = map(int, strip_ampm(t).split(":"))
            pm = t.endswith("PM")
            mins = (hh % 12 + (12 if pm else 0)) * 60 + mm
            vals.append((mins, t, date(2027, m, int(d))))
    lo = min(vals); hi = max(vals)
    return lo, hi


def human(d):
    return f"{d.day} {d.strftime('%B')}"


def faq_item(q, a, open_=False):
    return ('      <div class="accordion-item">\n'
            f'        <button class="accordion-q"><span>{html.escape(q, quote=False)}</span><span class="plus">+</span></button>\n'
            f'        <div class="accordion-a"><div class="accordion-a-inner">{html.escape(a, quote=False)}</div></div>\n'
            '      </div>\n')


def process(path):
    s = open(path, encoding="utf-8").read()
    slug = path.split("/")[-1][:-5]
    city = json.loads(html.unescape(re.search(r"data-city='([^']+)'", s).group(1)))
    name, cc, tz = city["name"], city["cc"], city["tz"]
    now = datetime.fromisoformat(TODAY + "T12:00:00").replace(tzinfo=ZoneInfo("Asia/Qatar")).astimezone(ZoneInfo(tz))
    d = now.date()
    blk = re.search(r'<details id="pty-%d-%d">(.*?)</details>' % (d.year, d.month), s, re.S)
    row = re.search(r'<tr data-d="%d">(.*?)</tr>' % d.day, blk.group(1), re.S)
    times = re.findall(r"<td>(.*?)</td>", row.group(1))[1:7]
    meth = re.search(r"calculated with the <strong>(.*?)</strong> method and <strong>(.*?)</strong> Asr", s)
    method, asr = meth.group(1), meth.group(2)
    asr_short = asr.split(" (")[0]
    lang = LANG_BY_CC.get(cc)
    nat = NAMES.get(lang)

    word = "namaz" if cc in UR_CC or cc in {"BD"} else "salah"
    h2 = f"{name} {word} time today"
    nat_head = ""
    if lang == "ur" and slug in CITY_UR:
        nat_head = f'<span class="ptq-nat" lang="ur" dir="rtl">{CITY_UR[slug]} میں آج نماز کے اوقات</span>'
    elif lang == "ar" and slug in CITY_AR:
        nat_head = f'<span class="ptq-nat" lang="ar" dir="rtl">مواقيت الصلاة اليوم في {CITY_AR[slug]}</span>'
    elif lang == "bn" and slug in CITY_BN:
        nat_head = f'<span class="ptq-nat" lang="bn">আজ {CITY_BN[slug]}-এ নামাজের সময়সূচি</span>'

    labels = ["Fajr", "Sunrise", "Dhuhr", "Asr", "Maghrib", "Isha"]
    lis = []
    for i, (lab, t) in enumerate(zip(labels, times)):
        small = f'<small lang="{lang}">{nat[i]}</small>' if nat else ""
        cls = ' class="sun"' if i == 1 else ""
        lis.append(f'<li{cls}><b>{lab}</b>{small}<span data-i="{i}">{t}</span></li>')

    line = ""
    if lang == "ur" and slug in CITY_UR:
        parts = []
        for i in (0, 2, 3, 4, 5):
            parts.append(f'{NAMES["ur"][i]} <span data-t="{i}">{strip_ampm(times[i])}</span> {UR_PART[i]}')
        line = (f'<p class="ptq-line" lang="ur" dir="rtl">آج {CITY_UR[slug]} میں نماز کے اوقات: ' + "، ".join(parts) +
                f' ({"اندازاً، حنفی عصر" if asr_short == "Hanafi" else "اندازاً"})۔</p>')
    elif lang == "ar" and slug in CITY_AR:
        parts = [f'{NAMES["ar"][i]} <span data-t="{i}">{strip_ampm(times[i])}</span> {"م" if times[i].endswith("PM") else "ص"}' for i in (0, 2, 3, 4, 5)]
        line = f'<p class="ptq-line" lang="ar" dir="rtl">مواقيت الصلاة اليوم في {CITY_AR[slug]} (تقريبية): ' + "، ".join(parts) + '.</p>'

    box = ('<!-- iwp:pt-today -->' + CSS +
           f'<div class="ptq" id="ptToday" data-tz="{tz}" data-city="{html.escape(name)}">'
           f'<h2>{html.escape(h2)}{nat_head}</h2>'
           f'<p class="ptq-date" id="ptqDate">{fmt_date(d)}</p>'
           f'<ul>{"".join(lis)}</ul>{line}'
           f'<p class="ptq-foot"><span>{html.escape(method)} method, {html.escape(asr_short)} Asr. Approximate: your mosque may differ by a few minutes.</span>'
           f'<a id="ptqWa" href="https://wa.me/" target="_blank" rel="noopener">Share on WhatsApp</a>'
           f'<button type="button" id="ptqCopy">Copy times</button>'
           f'<a href="#ptYear">Full 2027 timetable</a></p></div>' + JS + '<!-- /iwp:pt-today -->')

    s = re.sub(r"<!-- iwp:pt-today -->.*?<!-- /iwp:pt-today -->", "", s, flags=re.S)
    anchor = '<section class="section-light hub-body"><div class="wide">'
    assert anchor in s, path
    s = s.replace(anchor, anchor + "\n  " + box, 1)

    # --- FAQs (only once) ---
    if "iwp-faq-today" not in s:
        (mlo, mlo_t, mlo_d), (mhi, mhi_t, mhi_d) = year_range(s, 4)
        (ilo, ilo_t, ilo_d), (ihi, ihi_t, ihi_d) = year_range(s, 5)
        qa = [
            (f"What time is Maghrib in {name} today?",
             f"Maghrib in {name} begins at sunset, so it moves a little every day. In 2027 it is earliest around {human(mlo_d)} (about {mlo_t}) "
             f"and latest around {human(mhi_d)} (about {mhi_t}). Today's time is in the box at the top of this page. In Ramadan, Iftar is at Maghrib."),
            (f"What is the Isha namaz time in {name}?",
             f"Isha in {name} begins when the evening twilight has gone, calculated here with the {method} method. In 2027 it begins between about "
             f"{ilo_t} ({human(ilo_d)}) and {ihi_t} ({human(ihi_d)}). Sahih Muslim 612 gives its time as lasting until the middle of the night."),
        ]
        if lang == "ur":
            qa.append((f"{name} mein aaj namaz ka time kya hai?",
                       f"Aaj {name} mein Fajr, Zuhr, Asr, Maghrib aur Isha ka waqt is page ke sab se upar wale box mein hai. "
                       f"Yeh {method} ke tareeqe aur {asr_short} Asr se calculate kiya gaya hai; apni masjid ke waqt se chand minute ka farq ho sakta hai."))
        elif lang == "ar" and slug in CITY_AR:
            qa.append((f"ما هي مواقيت الصلاة اليوم في {CITY_AR[slug]}؟",
                       f"تجد أوقات الفجر والظهر والعصر والمغرب والعشاء اليوم في {CITY_AR[slug]} في المربع أعلى هذه الصفحة، "
                       f"محسوبة بطريقة {'أم القرى' if 'Umm al-Qura' in method else method}. قد تختلف عن مسجدك ببضع دقائق."))
        m = re.search(r'<script type="application/ld\+json" data-iwp="faq">(.*?)</script>', s, re.S)
        faq = json.loads(m.group(1))
        for q, a in qa:
            faq["mainEntity"].append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
        s = s[:m.start(1)] + json.dumps(faq, ensure_ascii=False) + s[m.end(1):]
        fs = s.find('<section class="cv-auto section-light" id="faq">')
        end = s.find("    </div>\n  </div>\n</section>", fs)
        assert fs > 0 and end > 0, path
        items = "<!-- iwp-faq-today -->\n" + "".join(faq_item(q, a) for q, a in qa)
        s = s[:end] + items + s[end:]

    # WebPage dateModified
    s = re.sub(r'("@type":"WebPage","name":"[^"]*","url":"[^"]*")(,"dateModified":"[^"]*")?',
               lambda mm: mm.group(1) + ',"dateModified":"%s"' % TODAY, s, count=1)
    open(path, "w", encoding="utf-8").write(s)


if __name__ == "__main__":
    files = sorted(glob.glob("prayer-times/*.html"))
    for f in files:
        process(f)
    print("updated", len(files), "city pages for", TODAY)
