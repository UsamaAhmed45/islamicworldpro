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
- Every article, the general one and the New Year ones too, must mention Ramadan until Eid al-Fitr
  (about 9 March 2027): one line in the intro, one short h2/h3 section that ties the topic to Ramadan
  (for example "Surah Al-Mulk in Ramadan nights"), one FAQ about Ramadan, and links to /ramadan and one
  Ramadan article in /blog/. Keep it natural and true: never invent a special Ramadan virtue for a
  surah, dua or act, and keep the article's own target keyword as the main topic.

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
| 9 ✅ 29 Dec | 09-taraweeh-prayer.json | taraweeh-prayer | how to pray taraweeh, rakats |
| 10 | 10-tajweed-rules-for-beginners.json | tajweed-rules-for-beginners | tajweed rules for beginners |
| 11 | 11-how-to-memorize-quran.json | how-to-memorize-quran | how to memorize quran fast |
| 12 | 12-salat-al-istikhara.json | salat-al-istikhara | istikhara dua and prayer |
| 13 | 13-six-kalimas.json | six-kalimas | 6 kalimas with translation |
| 14 | 14-umrah-step-by-step.json | umrah-step-by-step | how to perform umrah |
| 15 | 15-laylatul-qadr.json | laylatul-qadr | laylatul qadr dua and signs |
| 16 ✅ 30 Dec | 16-zakat-al-fitr.json | zakat-al-fitr | zakat al fitr / fitrana 2027 amount and rules |
| 17 ✅ 2 Jan | 17-last-ten-nights-of-ramadan.json | last-ten-nights-of-ramadan | last 10 nights of ramadan, itikaf |
| 18 ✅ 2 Jan | 18-eid-al-fitr-sunnahs.json | eid-al-fitr-sunnahs | eid prayer method and sunnahs |
| 19 | 19-six-fasts-of-shawwal.json | six-fasts-of-shawwal | 6 fasts of shawwal |
| 20 | 20-surah-al-kahf-friday.json | surah-al-kahf-friday | surah kahf on friday benefits |

Order: publish the Ramadan topics (4, 9, 15, 16, 17, 18) before 1 February 2027, so Google indexes them before Ramadan (expected 8 Feb 2027). Avoid overlapping existing pages: link to /azkar/*, /duas/*, /quran/* instead of repeating them.

Publish: `python3 tools/daily/publish.py tools/daily/articles/NN-slug.json`, then commit and push.

Note: never use the word "Lord" in translations or duas — use "Allah" (or "Rabb" where a noun is needed).


Bing, every day (Usama's request): send both new articles, /blog and / through IndexNow. If
api.indexnow.org refuses, use https://www.bing.com/indexnow?url=<full URL>&key=<key>, and put
whatever is still not accepted into the "IndexNow queue" in IMPROVEMENTS.md.

## Ramadan series — one extra article every day until Ramadan

Every daily run also publishes ONE article from this list (first row without ✅), on top of
the normal article from the table above. Each one should target the keywords shown, mention the
free Islamic World Pro app naturally as a Ramadan app (Sehri & Iftar times, reminders, Ramadan
widget, Ramadan timetable, the Qur'an in Ramadan reading plan) with a link to /#download, and link
to /ramadan, /ramadan-duas, /sehri-iftar-dua, /laylatul-qadr and /prayer-times where they fit.
Ramadan 1448 is expected to begin 8 February 2027 (Umm al-Qura), subject to moon sighting.

| # | File | Slug | Target keywords |
|--:|------|------|-----------------|
| R1 ✅ 24 Dec | r01-best-ramadan-app.json | best-ramadan-app | best app for Ramadan 2027, Ramadan app, Ramadan times app |
| R2 ✅ 25 Dec | r02-sehri-iftar-times-app.json | sehri-iftar-times-app | Sehri and Iftar times app, Sehri Iftar timings, suhoor and iftar time today |
| R3 ✅ 26 Dec | r03-ramadan-2027-start-date.json | ramadan-2027-start-date | when does Ramadan 2027 start, Ramadan 2027 date, first roza 2027 |
| R4 ✅ 27 Dec | r04-ramadan-calendar-2027.json | ramadan-calendar-2027 | Ramadan calendar 2027, Ramadan timetable 2027, Sehri Iftar calendar |
| R5 ✅ 28 Dec | r05-ramadan-timings-doha-2027.json | ramadan-timings-doha-2027 | Ramadan timings 2027 Doha Qatar, Sehri Iftar time Doha |
| R6 ✅ 29 Dec | r06-ramadan-timings-dubai-2027.json | ramadan-timings-dubai-2027 | Ramadan timings 2027 Dubai UAE, Iftar time Dubai |
| R7 ✅ 30 Dec | r07-ramadan-timings-pakistan-2027.json | ramadan-timings-pakistan-2027 | Ramzan timing 2027 Karachi Lahore Islamabad, Sehri o Iftar timing Pakistan |
| R8 ✅ 2 Jan | r08-ramadan-timings-saudi-2027.json | ramadan-timings-saudi-2027 | Ramadan timings 2027 Riyadh Jeddah Makkah, Imsakiyah 2027 |
| R9 ✅ 2 Jan | r09-ramadan-timings-uk-2027.json | ramadan-timings-uk-2027 | Ramadan timetable 2027 London Birmingham, UK Sehri Iftar times |
| R10 | r10-ramadan-preparation-checklist.json | ramadan-preparation-checklist | how to prepare for Ramadan, Ramadan checklist 2027 |
| R11 | r11-intention-for-fasting.json | intention-for-fasting | niyyah for fasting, roza ki niyat, intention for Ramadan fast |
| R12 | r12-what-to-eat-at-sehri.json | what-to-eat-at-sehri | best Sehri foods, healthy suhoor, what to eat at Sehri |
| R13 | r13-sunnah-of-iftar.json | sunnah-of-iftar | Sunnah of breaking the fast, dates at Iftar, Iftar etiquette |
| R14 | r14-who-is-excused-from-fasting.json | who-is-excused-from-fasting | who is exempt from fasting, sick, pregnant, travel, elderly |
| R15 | r15-fidya-and-kaffarah-2027.json | fidya-and-kaffarah-2027 | fidya 2027 amount, kaffarah for missed fasts |
| R16 | r16-fasting-while-travelling.json | fasting-while-travelling | fasting while travelling, musafir roza rules |
| R17 | r17-quran-in-ramadan-reading-plan.json | quran-in-ramadan-reading-plan | Quran reading plan for Ramadan, how much Quran per day in Ramadan (Sunnah-based; no "khatam" customs, gatherings or special meals) |
| R18 | r18-ramadan-for-kids.json | ramadan-for-kids | Ramadan for kids, teaching children to fast |
| R19 | r19-ramadan-for-new-muslims.json | ramadan-for-new-muslims | first Ramadan as a new Muslim, Ramadan guide for reverts |
| R20 | r20-fasting-at-work-and-exams.json | fasting-at-work-and-exams | fasting at work, studying while fasting, exams in Ramadan |
| R21 | r21-sadaqah-in-ramadan.json | sadaqah-in-ramadan | charity in Ramadan, sadaqah rewards, feeding a fasting person |
| R22 | r22-ramadan-mubarak-wishes.json | ramadan-mubarak-wishes | Ramadan Mubarak wishes 2027, Ramadan Kareem meaning, greetings |
| R23 | r23-ramadan-health-tips.json | ramadan-health-tips | staying healthy in Ramadan, avoiding thirst and headaches while fasting |
| R24 | r24-duas-for-ramadan-ashras.json | duas-for-ramadan-ashras | three ashras of Ramadan duas (state clearly that the narration dividing Ramadan into three parts is weak) |
| R25 | r25-ramadan-goals.json | ramadan-goals | Ramadan goals, daily Ramadan routine, Ramadan planner |

When every R-row is done, add new Ramadan topics with high search interest (for example more
city timetables: Riyadh, Abu Dhabi, Kuwait, Muscat, Lahore, Dhaka, Jakarta, Kuala Lumpur, Istanbul,
London) and keep going until Ramadan ends; after Eid switch the extra article to Shawwal and
general topics.

## New Year series — published as the general article until 1 January 2027

Until 1 January 2027 (Asia/Qatar), the daily GENERAL article comes from this list first
(first row without ✅). From 2 January, go back to the main table. Write these with care:
on whether celebrating 1 January is allowed, scholars differ — present the main views fairly,
without a fatwa, and suggest asking a local scholar. There is no special Sunnah dua or prayer
for 1 January or for the Hijri new year; say so plainly, and share general authentic duas
(and the dua on seeing the new moon, Jami` at-Tirmidhi 3451, graded hasan) instead.
Dates below come from the Umm al-Qura calendar and may differ by a day with moon sighting.

| # | File | Slug | Target keywords |
|--:|------|------|-----------------|
| N1 ✅ 24 Dec | n01-new-year-in-islam.json | new-year-in-islam | new year in Islam, is celebrating new year haram, Islamic view of 1 January |
| N2 ✅ 25 Dec | n02-new-year-dua.json | new-year-dua | new year dua, dua for the new year 2027, prayer for a blessed year |
| N3 ✅ 26 Dec | n03-new-year-goals-for-muslims-2027.json | new-year-goals-for-muslims-2027 | new year resolutions for Muslims 2027, Islamic goals for the year |
| N4 ✅ 27 Dec | n04-islamic-calendar-2027.json | islamic-calendar-2027 | Islamic calendar 2027, Hijri dates 2027: Rajab, Shaban, Ramadan (from ~8 Feb), Eid al-Fitr (~9–10 Mar), Arafah and Eid al-Adha (~16–17 May), Islamic new year 1449 (~6 Jun), Ashura (~15 Jun) |
| N5 ✅ 28 Dec | n05-islamic-new-year-1449.json | islamic-new-year-1449 | Islamic new year 2027, 1 Muharram 1449 date, Hijri new year, Ashura fasting (publish in this slot only if N1–N4 are done; otherwise keep it for late May 2027) |

## Extra articles (asked for by the owner)

| # | File | Slug | Target keywords |
|--:|------|------|-----------------|
| X1 ✅ 30 Dec | x01-islamic-stickers.py → .json | islamic-stickers-for-whatsapp | Islamic stickers, Ramadan stickers, Ramzan stickers, Jumma Mubarak sticker, Eid Mubarak stickers, Urdu Islamic stickers |

When the app release with the Stickers screen is live, change "not in the current version yet" in x01 (.py) and publish it again. Link to this page from R22 (Ramadan Mubarak wishes).
