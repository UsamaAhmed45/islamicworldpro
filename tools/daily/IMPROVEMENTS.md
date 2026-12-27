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

## Backlog (pick from the top; add new ideas at the bottom)
- [ ] Roman Urdu + Hindi meaning sections on the 21 topic dua pages (duas/dua-for-*.html,
      dua-before-eating, dua-e-qunoot, dua-for-travelling)
- [ ] Urdu meanings for every dhikr on azkar/after-salah, through-the-day, on-the-journey,
      refuge-and-safety, home-and-family and the other azkar sub-pages that lack them
- [ ] Prayer-times city pages that rank badly on desktop (medina 47, karachi 26,
      islamabad 21, cairo 22, istanbul 21, dhaka 18): unique, accurate city content
      (Ramadan 2027 approximate Sehri/Iftar ranges, local calculation method, Jumu'ah note,
      Qibla bearing computed from coordinates), FAQ schema, links to nearby cities
- [ ] New dua pages for high-search duas with no page yet (check duas/ first), e.g.
      dua after adhan, dua when entering/leaving the toilet, dua for new clothes,
      dua when angry already exists — verify each before creating
- [ ] Durood Ibrahimi page (Arabic, Urdu, Roman Urdu, English; Sahih al-Bukhari 3370)
- [ ] Ramadan 2027 countdown on /ramadan and the homepage (days to 8 Feb 2027, subject
      to moon sighting)
- [ ] /islamic-date-today: Hijri-Gregorian converter and the upcoming key dates of 1448
- [ ] Add dua-tools (save/copy/WhatsApp/count) to azkar sub-pages and /ramadan-duas
- [ ] Internal links: "Related duas" blocks between topic dua pages and Qur'anic dua pages
- [ ] Image alt text, missing width/height, lazy-loading audit across top pages
- [ ] Breadcrumb schema on pages that lack it; check all JSON-LD parses site-wide
- [ ] 404 page: search box and links to the most visited pages
- [ ] Accessibility: buttons with aria-labels, colour contrast on chips and links

## Done log
- 2026-12-26: 41 dua/azkar titles and descriptions rewritten; cut-off descriptions fixed.
- 2026-12-27: Roman Urdu/Hindi meanings, word-by-word tables and Urdu FAQs on 15 dua
  pages; dua-tools.js (save, copy, WhatsApp, share, counter, streak) on all 36 dua pages;
  saved duas on /duas; full Urdu for morning (19) and evening (18) azkar; Namaz e Janaza
  Thana, Durood, Urdu and Roman Urdu; popular-duas links on the homepage and /azkar.
