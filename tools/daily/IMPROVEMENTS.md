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
   suggest paid tools, plans, ads or connectors. Search data comes from the daily check in
   tools/daily/SEARCH.md (newest entry first) or the free exports Usama sends; use the newest
   priorities there or below (pages at position 5–20 with many
   impressions first).
2. Run `python3 tools/seo_check.py` before and after the day's work and fix what it finds
   (title 5–70, description 25–160, one h1, canonical, lang, image alt text, JSON-LD,
   duplicates). These are the errors Bing reports. privacy.html has two h1 (English and
   Urdu) on purpose.
3. After deploying, send the new and changed pages through IndexNow (Bing, Yandex). Stop
   at the first rate limit and say how many were accepted.
   Then use what is left of the limit on the "IndexNow queue" below, from the top, and
   delete each path from the queue once it returns 200 or 202.
   If api.indexnow.org refuses or is rate limited, send the same request to
   https://www.bing.com/indexnow?url=<full URL>&key=<key> (it accepted 88 pages in a row on
   28 Dec 2026). An answer without an error, even an empty or binary one, means accepted.
   Anything still not accepted goes into the queue below. Usama asked for this every day.
4. The daily report is short, in simple English, in this order: (a) Clicks: clicks,
   impressions and average position from the newest export, with its date, against the one
   before; if there is no new export say so and never guess numbers; (b) Website: what was
   updated today; (c) Google and Bing: what was sent, accepted or fixed; (d) App: 1-2 app
   ideas that follow from what people search for (ideas only, the app code is not in this
   repo); (e) Needs updating next; (f) To grow: one free thing Usama can do today.
Export history: 25 Dec 04:00 - 26 Dec 03:00: 35 clicks, 3,687 impressions.
26 Dec 06:00 - 27 Dec 05:00: 31 clicks, 3,880 impressions (mobile position 8.1, desktop 29.7).
28 days, 29 Nov - 26 Dec (read in Search Console): 372 clicks, 35,744 impressions, mobile position 9.1,
desktop 32.4. By section (impressions/clicks): prayer-times 9,607/5, duas 6,688/21, blog 5,864/79, azkar 4,933/72,
home 1,345/87. /prayer-times/lahore 2,023/0 at 27.3; karachi 696/0 at 23.1.
One page per search: /azkar = "daily azkar"; /azkar/morning-azkar = "morning azkar after fajr"; /azkar/evening-azkar =
"evening azkar". Keep it that way (Google was showing /azkar for "morning azkar": 533 impressions at 9.9 against 7.8).

Priorities from the Search Console export of 27 Dec 2026 (page: impressions in 24 h, position):
hasbunallah-wa-nimal-wakeel 449, 9.0 · azkar 297, 8.4 · blog/new-year-in-islam 193, 6.3 ·
blog/new-year-dua 169, 6.9 · rabbana-atina 165, 8.0 · azan-alarm 131, 7.0 ·
blog/best-islamic-app 98, 13.5 · sehri-iftar-dua 73, 11.0 · rabbana-zalamna-anfusana 70, 7.7 ·
blog/ramadan-2027-start-date 69, 7.9 · rabbi-zidni-ilma 69, 9.6 · dua-for-rizq 52, 12.8 ·
azkar/janaza-prayer 51, 11.4 · dua-for-healing 39, 15.1 · namaz 38, 14.2

## IndexNow queue (paths not yet accepted; 10-20 a day)
(Empty: all 84 paths were accepted by Bing with status 200 on 2026-12-28, evening. Add new or rate-limited paths here.)
- / (2026-12-29: answer came from a stored copy of 27 Dec, so resend)
- /duas/nazar-ki-dua (2026-12-29 improvements run: fetch blocked by a permission check, not sent)
- /duas/dua-for-good-character (2026-12-29 improvements run: fetch blocked by a permission check, not sent)
- /prayer-times/lahore (2026-12-29 improvements run: fetch blocked by a permission check, not sent)
- /prayer-times/karachi (2026-12-29 improvements run: fetch blocked by a permission check, not sent)
- /prayer-times (2026-12-29 improvements run: fetch blocked by a permission check, not sent)
- /azkar/morning-azkar (2026-12-29 improvements run: fetch blocked by a permission check, not sent)
- /azkar/evening-azkar (2026-12-29 improvements run: fetch blocked by a permission check, not sent)
- /tasbih (2026-12-29 improvements run: fetch blocked by a permission check, not sent)
- /zakat-calculator (2026-12-29 improvements run: fetch blocked by a permission check, not sent)
- /blog/ramadan-timings-pakistan-2027 (2026-12-30 daily articles run: fetch blocked by a permission check, not sent)
- /blog/zakat-al-fitr (2026-12-30 daily articles run: fetch blocked by a permission check, not sent)
- /blog (2026-12-30 daily articles run: fetch blocked by a permission check, not sent)

## Backlog (pick from the top; add new ideas at the bottom)
- [x] (done 2026-12-29 on all 109 city pages: "namaz time today" box, Urdu/Arabic names + answer line, Maghrib/Isha FAQs,
      homepage + /ur/ + /hi/ + /namaz city links.) NEXT: re-run `python3 tools/pt_today.py` every run so the pre-filled date
      stays fresh for crawlers; watch Lahore/Karachi position in Search Console after 10 Jan 2027
- Do not change titles of /azkar, morning/evening azkar, Hasbunallah, Rabbana Atina, Sabr Ki Dua Namaz e Janaza, or the guides
  new-year-in-islam, new-year-dua and ramadan-2027-start-date before 18 Jan 2027:
  they were changed or settled on 28 Dec 2026 and need time to show a result
- [x] Urdu meanings: every dhikr on every azkar sub-page already has one (checked 2026-12-29). Roman Urdu added to
      morning + evening azkar 2026-12-29; still to do: Roman Urdu on after-salah, through-the-day (40), refuge-and-safety
- [ ] (Ramadan + Jumu'ah FAQs added to all 109 on 2026-12-27; still to do: longer unique city
      text) Prayer-times city pages that rank badly on desktop (medina 47, karachi 26,
      islamabad 21, cairo 22, istanbul 21, dhaka 18): unique, accurate city content
      (Ramadan 2027 approximate Sehri/Iftar ranges, local calculation method, Jumu'ah note,
      Qibla bearing computed from coordinates), FAQ schema, links to nearby cities
- [ ] More dua pages (thunder, graves, new moon, sayyidul istighfar done 2026-12-28; entering
      home is covered by dua-for-leaving-home; mirror dua is weakly graded): dua for distress
      "la ilaha illallahul azimul halim" (Bukhari 6346), dua for good character, dua after
      eating (Abu Dawud 4023) — check existing pages first
- [ ] Accessibility (FAQ accordions got aria-expanded/aria-controls site-wide on 2026-12-29): colour contrast on chips and links,
      type="button" on nav toggle
- [x] Printable /ramadan-duas (print button + print CSS) done 2026-12-29
- [ ] Ayatul Kursi / Four Quls / Surah Mulk audio-and-meaning landing pages: check /quran
      and /blog first; add Roman Urdu + Hindi meaning blocks where pages exist
- [ ] Eid al-Fitr 2027 page (expected ~9 March): Eid prayer method, takbirat, Sunnahs,
      Eid greetings — check PLAN.md row 18 first; if reserved, only add tools/links

- [ ] Hadith pages ("Crawled - currently not indexed": ~1,135 in Search Console, mostly
      Sahih al-Bukhari pages with the same English text as other sites): keep adding unique
      value in batches — chapter (bab) title, links to related hadith in the same chapter,
      and re-run python3 tools/hadith_related.py whenever a new page cites a Bukhari hadith

- [ ] Zakat calculator: Urdu/Roman Urdu version of the labels (toggle) and link it from /ur/ and /hi/ text
      (tola converter done 2026-12-29)
- [ ] Ramadan countdown on 10 more city pages (Islamabad, Mumbai, Delhi, Hyderabad, Abu Dhabi,
      Jeddah, Makkah, Kuala Lumpur, Birmingham, Toronto) — reuse data-ramadan-countdown
- [x] /tasbih presets with sources (Astaghfirullah wa atubu ilayh, SubhanAllahi wa bihamdihi, La ilaha illallahu wahdahu 100) 2026-12-29
- [ ] Printable "Ramadan 2027 Sehri/Iftar card" per big city (A5 print CSS, no PDF claim),
      linked from the 29-day table — people print and share these in WhatsApp groups
- [ ] Sahih Bukhari pages for hadith cited on new dua pages (6306, 1909, 5016, 2276, 5678,
      5641, 4563): check "This hadith is explained in" picks up the new dua pages via
      tools/hadith_related.py (add a dua-page source to the script if it only reads blog/)
- [x] Homepage "Today": the daily section already links /islamic-date-today and has the Ramadan countdown (checked 2026-12-29)

- [ ] Roman Urdu meaning lines on after-salah (13) and through-the-day (40) azkar, same d-ro pattern as morning/evening
- [ ] More Urdu-search dua pages with no page yet: "safar ki dua" exists as dua-for-travelling (check title has "safar ki dua"),
      "ghar mein dakhil hone ki dua", "sone ki dua" (blog exists: link it from /duas instead of a new page), "jumma ki dua" (check PLAN row 7)
- [ ] City pages: own og:image per country (Pakistan, India, Saudi, UAE, UK) instead of video-poster.webp, for nicer WhatsApp previews
- [ ] /prayer-times/<city>: "Sehri time today" line in the today box during Ramadan (8 Feb - 9 Mar 2027) using the 29-day table
- [ ] Nazar ki dua: Hindi FAQ and a link from /azkar/refuge-and-safety and /blog/ayatul-kursi; watch which of nazar-ki-dua and
      dua-for-protection Google shows for "evil eye dua"
- [ ] Qada namaz tracker tool (/namaz#qada) saved on device — wait for PLAN row 8 article, then link both ways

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
- 2026-12-28: 4 new dua pages (Sayyidul Istighfar, chand dekhne ki dua with 2027 crescent
  dates, qabristan ki dua, dua when hearing thunder) with Urdu/Roman Urdu/Hindi + FAQ schema;
  new /zakat-calculator (any currency, gold + silver nisab, private, saved on device);
  Roman Urdu + Hindi on dua-e-qunoot and all 8 Ramadan duas; Urdu for 9 after-salah azkar +
  Muslim 597 sources; ruqyah step-by-step + Ayyub dua on dua-for-healing; 7 Sunnah rizq
  actions on dua-for-rizq; "how many times" section on Hasbunallah; extra FAQs (visible +
  schema) on 6 pages; Ramadan countdown on 10 city pages (+ note contrast fix); Laylatul Qadr
  odd-nights .ics + WhatsApp share; HowTo schema on wudu and salah guides; broken ﷺ symbol
  fixed in 3 guides; links to new pages from homepage, /duas, site map, /ur/, /hi/, 8 azkar/dua
  pages, /islamic-date-today, /ramadan and the zakat guide.
- 2026-12-28 (evening): 11 dua references corrected on the azkar pages; new guide
  /blog/best-islamic-apps-2027 linked from 4 app guides; 88 pages sent to Bing, all accepted.
- 2026-12-28 (night): /azkar, morning and evening azkar titles/h1 separated by search; Urdu tarjuma in the first box of
  12 dua pages; h1 of Hasbunallah and Rabbana Atina and title of Sabr Ki Dua match real searches; dua links on /quran and
  4 surah pages; New Year 2027 box (iwp:newyear-2027) on homepage, /duas, /islamic-date-today (remove after 7 Jan 2027);
  "Lord" removed from daily-posts.json and 99 names; night-theme fix for dua cards on 14 pages.
- 2026-12-28 (late night): /azkar/janaza-prayer: title/h1 for "namaz e janaza ka tarika, niyat", quick table with jump links,
  Urdu summary, common Urdu niyat (marked as not from a hadith); night-theme text fixed there, on 6 guides and 109 city pages.
- 2026-12-28 (late night): titles of 3 guides matched to real searches (new year haram, dua for new year, roza 2027), Urdu
  summary in their first box, own share images in assets/img/og/ for the two New Year guides.
- 2026-12-29: "namaz time today" box (crawlable times, Urdu/Arabic/Bengali/Turkish/Malay/Persian names, Urdu or Arabic answer line,
  WhatsApp share + copy) and 2-3 FAQs (Maghrib, Isha, Roman Urdu/Arabic) on 109 city pages via tools/pt_today.py; WebPage dateModified;
  /prayer-times title shortened + 2 FAQs; new /duas/nazar-ki-dua and /duas/dua-for-good-character (linked from /duas, site map,
  homepage, /ur/, /hi/, 6 dua pages, llms.txt); Roman Urdu on 37 morning/evening azkar (+ flashcards); tasbih 100-a-day presets;
  zakat tola converter; printable /ramadan-duas; Urdu + Roman Urdu summary and 9 more city links on /namaz; homepage + /ur/ + /hi/
  city links; rizq and healing titles for Urdu searches; FAQ accordions accessible site-wide; hadith_related re-run (137 cited).
