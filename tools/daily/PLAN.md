# Daily SEO articles — 15-day plan

One deep article a day (1,800–2,500 words), each with Arabic text where relevant,
an English translation, exact references (Qur'an surah:ayah, hadith collection + number),
a FAQ (FAQPage schema), internal links to the matching page on this site
(/quran/..., /duas, /azkar, /prayer-times, /hadith/...) and a natural mention of the app.

Rules
- Qur'an translation: Pickthall (public domain), from assets/data/quran/tr/en-pickthall/<surah>.json.
  Arabic: assets/data/quran/mushaf/*.json.
- Hadith: only authentic, referenced narrations; check wording against assets/data/hadith
  where possible. Cite standard numbering (e.g. Sahih al-Bukhari 5010, Sahih Muslim 810).
- No fatwa-style rulings on disputed matters; mention differences of opinion and advise a local scholar.
- Do not copy text from other websites. Write originally.

| Day | File | Slug | Target keyword |
|----:|------|------|----------------|
| 1 ✅ 5 Dec | 01-ayatul-kursi.json | ayatul-kursi | ayatul kursi (Arabic, meaning, benefits) |
| 2 ✅ 16 Dec | 02-duas-before-sleeping.json | duas-before-sleeping | dua before sleeping |
| 3 | 03-surah-yaseen.json | surah-yaseen | surah yaseen benefits / how to read |
| 4 ✅ 23 Dec | 04-ramadan-fasting-rules.json | ramadan-fasting-rules | what breaks the fast / roza rules (Ramadan 2027) |
| 5 ✅ 17 Dec | 05-how-to-wake-up-for-fajr.json | how-to-wake-up-for-fajr | how to wake up for fajr |
| 6 | 06-surah-al-mulk.json | surah-al-mulk | surah mulk benefits |
| 7 | 07-jummah-sunnahs.json | jummah-sunnahs | sunnahs of jummah / friday |
| 8 | 08-how-to-make-up-missed-prayers.json | how-to-make-up-missed-prayers | qada namaz / missed prayers |
| 9 | 09-taraweeh-prayer.json | taraweeh-prayer | how to pray taraweeh, rakats |
| 10 | 10-tajweed-rules-for-beginners.json | tajweed-rules-for-beginners | tajweed rules for beginners |
| 11 | 11-how-to-memorize-quran.json | how-to-memorize-quran | how to memorize quran fast |
| 12 | 12-salat-al-istikhara.json | salat-al-istikhara | istikhara dua and prayer |
| 13 | 13-six-kalimas.json | six-kalimas | 6 kalimas with translation |
| 14 | 14-umrah-step-by-step.json | umrah-step-by-step | how to perform umrah |
| 15 | 15-laylatul-qadr.json | laylatul-qadr | laylatul qadr dua and signs |
| 16 | 16-zakat-al-fitr.json | zakat-al-fitr | zakat al fitr / fitrana 2027 amount and rules |
| 17 | 17-last-ten-nights-of-ramadan.json | last-ten-nights-of-ramadan | last 10 nights of ramadan, itikaf |
| 18 | 18-eid-al-fitr-sunnahs.json | eid-al-fitr-sunnahs | eid prayer method and sunnahs |
| 19 | 19-six-fasts-of-shawwal.json | six-fasts-of-shawwal | 6 fasts of shawwal |
| 20 | 20-surah-al-kahf-friday.json | surah-al-kahf-friday | surah kahf on friday benefits |

Order: publish the Ramadan topics (4, 9, 15, 16, 17, 18) before 1 February 2027, so Google indexes them before Ramadan (expected 8 Feb 2027). Avoid overlapping existing pages: link to /azkar/*, /duas/*, /quran/* instead of repeating them.

Publish: `python3 tools/daily/publish.py tools/daily/articles/NN-slug.json`, then commit and push.

Note: never use the word "Lord" in translations or duas — use "Allah" (or "Rabb" where a noun is needed).
