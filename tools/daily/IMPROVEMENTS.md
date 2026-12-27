# Daily site improvements — log and backlog

A scheduled task improves islamicworldpro.com every day (separate from the two daily
articles in PLAN.md). Each run does 20–30 concrete improvements, checks them, pushes,
logs them here and reports to Usama.

Rules for every run
- Authentic only: Qur'an as surah:ayah (Arabic from assets/data/quran/mushaf, Pickthall
  from assets/data/quran/tr/en-pickthall), hadith with collection + sunnah.com number;
  say plainly when a narration is weak; no fatwas on disputed matters (give main views,
  suggest a local scholar). Never invent virtues, counts or numbers.
- Never write the word "Lord" (English or Urdu): use "Allah", or "Rabb" where a noun is
  needed. No Qur'an "khatam" customs (gatherings, meals, fixed khatam duas).
- Never copy text from other websites. Never delete pages or change existing URLs.
- Do not touch tools/daily/PLAN.md rows, tools/daily/articles/ or today's blog posts:
  those belong to the daily article task. Never create a page that duplicates an
  existing page or a topic still waiting in PLAN.md.
- Titles <= 60 chars, meta descriptions 130–160 chars, full sentences.
- Every new internal link must resolve to a file in the repo.
- Test on a phone viewport (Playwright, Pixel 7) before pushing: no JS errors, no
  sideways scrolling, tools work.

## Search work: Google AND Bing, every run
Usama has both Google Search Console and Bing Webmaster Tools set up for the site.
1. FREE ONLY: this is a free project for the Ummah with no budget. Never use, add or
   suggest paid tools, plans, ads or connectors. Search data comes from the free exports
   Usama sends; use the newest priorities below (pages at position 5–20 with many
   impressions first).
2. Run `python3 tools/seo_check.py` before and after the day's work and fix what it finds
   (title 5–70, description 25–160, one h1, canonical, lang, image alt text, JSON-LD,
   duplicates). These are the errors Bing reports. privacy.html has two h1 (English and
   Urdu) on purpose.
3. After deploying, send the new and changed pages through IndexNow (Bing, Yandex). Stop
   at the first rate limit and say how many were accepted.
   Then use what is left of the limit on the "IndexNow queue" below, from the top, and
   delete each path from the queue once it returns 200 or 202.
4. The daily report is short, in simple English, in this order: (a) Clicks: clicks,
   impressions and average position from the newest export, with its date, against the one
   before; if there is no new export say so and never guess numbers; (b) Website: what was
   updated today; (c) Google and Bing: what was sent, accepted or fixed; (d) App: 1-2 app
   ideas that follow from what people search for (ideas only, the app code is not in this
   repo); (e) Needs updating next; (f) To grow: one free thing Usama can do today.
Export history: 25 Dec 04:00 - 26 Dec 03:00: 35 clicks, 3,687 impressions.
26 Dec 06:00 - 27 Dec 05:00: 31 clicks, 3,880 impressions (mobile position 8.1, desktop 29.7).

Priorities from the Search Console export of 27 Dec 2026 (page: impressions in 24 h, position):
hasbunallah-wa-nimal-wakeel 449, 9.0 · azkar 297, 8.4 · blog/new-year-in-islam 193, 6.3 ·
blog/new-year-dua 169, 6.9 · rabbana-atina 165, 8.0 · azan-alarm 131, 7.0 ·
blog/best-islamic-app 98, 13.5 · sehri-iftar-dua 73, 11.0 · rabbana-zalamna-anfusana 70, 7.7 ·
blog/ramadan-2027-start-date 69, 7.9 · rabbi-zidni-ilma 69, 9.6 · dua-for-rizq 52, 12.8 ·
azkar/janaza-prayer 51, 11.4 · dua-for-healing 39, 15.1 · namaz 38, 14.2

## IndexNow queue (paths not yet accepted; 10-20 a day)
- /duas/dua-after-adhan
- /duas/dua-after-wudu
- /duas/dua-before-eating
- /duas/dua-e-qunoot
- /duas/dua-for-anger
- /duas/dua-for-anxiety
- /duas/dua-for-children
- /duas/dua-for-debt
- /duas/dua-for-entering-masjid
- /duas/dua-for-entering-toilet
- /duas/dua-for-forgiveness
- /duas/dua-for-guidance
- /duas/dua-for-hardship
- /duas/dua-for-healing
- /duas/dua-for-knowledge
- /duas/dua-for-leaving-home
- /duas/dua-for-marriage
- /duas/dua-for-new-clothes
- /duas/dua-for-parents
- /duas/dua-for-patience
- /duas/dua-for-protection
- /duas/dua-for-rain
- /duas/dua-for-rizq
- /duas/dua-for-sneezing
- /duas/dua-for-the-deceased
- /duas/dua-for-travelling
- /duas/dua-of-yunus
- /duas/dua-when-waking-up
- /duas/durood-ibrahimi
- /duas/rabbana-afrigh-alayna-sabran
- /duas/rabbana-hablana
- /duas/rabbana-la-tuakhidhna
- /duas/rabbana-la-tuzigh-qulubana
- /duas/rabbana-taqabbal-minna
- /duas/rabbana-zalamna-anfusana
- /duas/rabbi-ighfir-li-wa-liwalidayya
- /duas/rabbi-inni-lima-anzalta
- /duas/rabbi-irhamhuma
- /duas/rabbi-ishrah-li-sadri
- /duas/rabbi-zidni-ilma
- /ramadan
- /ramadan-duas
- /99-names-of-allah
- /azan-alarm
- /azkar
- /azkar/after-salah
- /azkar/hajj-and-umrah
- /azkar/home-and-family
- /azkar/on-the-journey
- /azkar/refuge-and-safety
- /azkar/returning-to-him
- /azkar/rizq-and-barakah
- /azkar/seeking-knowledge
- /azkar/shifa-and-healing
- /azkar/the-sacred-journey
- /azkar/wind-and-rain
- /blog
- /blog/ayatul-kursi
- /blog/best-islamic-app
- /blog/best-islamic-app-in-urdu
- /blog/best-prayer-times-app
- /blog/best-quran-app
- /blog/best-quran-memorization-app
- /blog/best-ramadan-app
- /blog/duas-before-sleeping
- /blog/how-to-calculate-zakat
- /blog/how-to-perform-wudu
- /blog/how-to-pray-salah
- /blog/how-to-wake-up-for-fajr
- /blog/islam360-alternative
- /blog/islamic-app-without-ads
- /blog/muslim-pro-alternative
- /blog/new-year-dua
- /blog/new-year-goals-for-muslims-2027
- /blog/ramadan-fasting-rules
- /duas
- /hadith
- /hajj-umrah
- /islamic-date-today
- /laylatul-qadr
- /namaz
- /prayer-times
- /quran
- /tasbih

## Backlog (pick from the top; add new ideas at the bottom)
- [ ] Roman Urdu + Hindi for dua-e-qunoot (only topic page left; its layout differs)
- [ ] Urdu meanings for every dhikr on azkar/after-salah, through-the-day, on-the-journey,
      refuge-and-safety, home-and-family and the other azkar sub-pages that lack them
- [ ] (Ramadan + Jumu'ah FAQs added to all 109 on 2026-12-27; still to do: longer unique city
      text) Prayer-times city pages that rank badly on desktop (medina 47, karachi 26,
      islamabad 21, cairo 22, istanbul 21, dhaka 18): unique, accurate city content
      (Ramadan 2027 approximate Sehri/Iftar ranges, local calculation method, Jumu'ah note,
      Qibla bearing computed from coordinates), FAQ schema, links to nearby cities
- [ ] More dua pages with no page yet (check duas/ first): dua for entering home, dua for
      looking in the mirror, dua when it thunders, dua for a new baby (tahnik), dua for
      visiting graves, dua for istikhara already in azkar — verify each before creating
- [ ] Accessibility: buttons with aria-labels, colour contrast on chips and links
- [ ] Urdu meanings for every Ramadan dua on /ramadan-duas (some have Urdu, none have
      Roman Urdu/Hindi) and a "Ramadan duas" printable PDF-style section
- [ ] Ramadan countdown on the 10 biggest prayer-times city pages (Karachi, Lahore, Dhaka,
      London, Dubai, Doha, Riyadh, Cairo, Istanbul, Jakarta) linking to their 29-day table
- [ ] Laylatul Qadr: "odd nights 2027" calendar with dates (21, 23, 25, 27, 29 Ramadan →
      expected evenings), computed from 8 Feb start, labelled approximate
- [ ] Ayatul Kursi / Four Quls / Surah Mulk audio-and-meaning landing pages: check /quran
      and /blog first; add Roman Urdu + Hindi meaning blocks where pages exist
- [ ] Zakat calculator page (gold/silver nisab inputs entered by the user, no live prices
      claimed) linking to /blog/how-to-calculate-zakat — Ramadan is peak zakat season
- [ ] HowTo schema on /blog/how-to-perform-wudu and /blog/how-to-pray-salah steps
- [ ] Hindi (hi/) and Urdu (ur/) landing pages: link the 7 new everyday dua pages
- [ ] Eid al-Fitr 2027 page (expected ~9 March): Eid prayer method, takbirat, Sunnahs,
      Eid greetings — check PLAN.md row 18 first; if reserved, only add tools/links

- [ ] Hadith pages ("Crawled - currently not indexed": ~1,135 in Search Console, mostly
      Sahih al-Bukhari pages with the same English text as other sites): keep adding unique
      value in batches — chapter (bab) title, links to related hadith in the same chapter,
      and re-run python3 tools/hadith_related.py whenever a new page cites a Bukhari hadith

## Done log
- 2026-12-26: 41 dua/azkar titles and descriptions rewritten; cut-off descriptions fixed.
- 2026-12-27: Roman Urdu/Hindi meanings, word-by-word tables and Urdu FAQs on 15 dua
  pages; dua-tools.js (save, copy, WhatsApp, share, counter, streak) on all 36 dua pages;
  saved duas on /duas; full Urdu for morning (19) and evening (18) azkar; Namaz e Janaza
  Thana, Durood, Urdu and Roman Urdu; popular-duas links on the homepage and /azkar.
- 2026-12-27 (run 2): 7 new dua pages (Durood Ibrahimi, dua after adhan, after wudu, waking
  up, toilet, new clothes, sneezing) with Urdu/Roman Urdu/Hindi + FAQ schema, linked from
  /duas, site map, homepage and 4 guides; Urdu, Roman Urdu and Hindi meanings for all 61 duas
  on 20 topic dua pages + Urdu FAQ each; themed "Related duas" on 43 dua pages; Ramadan 2027
  countdown (add-to-calendar .ics, share) on homepage, /ramadan, /ramadan-duas,
  /islamic-date-today; dua tools on /ramadan-duas; 404 search + absolute asset paths;
  Ramadan Sehri/Iftar + Jumu'ah FAQs (visible + schema) on 109 city pages; image
  width/height on /videos; privacy breadcrumb. (Hijri converter already existed; azkar
  sub-pages already have their own tools via azkar.js.)
- 2026-12-27 (evening): "This hadith is explained in" (114 cited hadith) and "Related on
  Islamic World Pro" topic links added to 3,667 Sahih al-Bukhari pages via tools/hadith_related.py.
- 2026-12-27 (night): Bing verified; alt text on 64+ images; 161 meta descriptions cut to
  160 characters; 7,546 over-long titles (mostly hadith pages) cut to 70; tools/seo_check.py.
