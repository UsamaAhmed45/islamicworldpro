#!/usr/bin/env python3
"""Builds x01-islamic-stickers.json and /assets/img/stickers from the app's sticker packs.
   python3 tools/daily/articles/x01-islamic-stickers.py && python3 tools/daily/publish.py tools/daily/articles/x01-islamic-stickers.json --date 2026-12-30"""
import json, os, pathlib, html
from PIL import Image
R = pathlib.Path(__file__).resolve().parents[3]; SRC = R / 'assets/app-stickers'; OUT = R / 'assets/img/stickers'; OUT.mkdir(exist_ok=True)
B = 'https://islamicworldpro.com'; S = '/assets/img/stickers/'
# file, web name, title, what it says / when to send it
RAM = [('01_ramadan','ramadan-mubarak-sticker','Ramadan Mubarak','“Blessed Ramadan”. Send it when the month begins.'),
('02_chand','chand-mubarak-sticker','Chand Mubarak','“Blessed moon”. For the night the crescent is announced.'),
('03_kareem','ramadan-kareem-sticker','Ramadan Kareem','“Generous Ramadan”, in Arabic script.'),
('04_sehri','sehri-ka-waqt-sticker','Sehri ka waqt','“Time for Sehri”. A friendly wake-up for the family group.'),
('05_sabr','roza-sabr-sticker','Roza sabr sikhata hai','“Fasting teaches patience”.'),
('06_iftar','iftar-mubarak-sticker','Iftar Mubarak','“Blessed Iftar”. For the minutes around Maghrib.'),
('07_quran','ramadan-quran-ka-mahina-sticker','Ramadan, Quran ka mahina','“Ramadan, the month of the Qur’an”.'),
('08_roza','mera-roza-hai-sticker','Mera roza hai','“I am fasting”.'),
('09_laylah','laylatul-qadr-sticker','Laylatul Qadr','“The Night of Decree”. For the last ten nights.'),
('10_taraweeh','taraweeh-sticker','Taraweeh ke liye chalein','“Let us go to Taraweeh”.'),
('11_dua','iftar-dua-sticker','Iftar mein dua yaad rakhein','“Remember dua at Iftar”.'),
('12_eid','eid-mubarak-boy-sticker','Eid Mubarak','“Blessed Eid”. For the morning of Eid.')]
BOY = [('01_salam','assalamu-alaikum-boy-sticker','Assalamu Alaikum','“Peace be upon you”.'),
('02_walaikum','walaikum-assalam-boy-sticker','Wa Alaikum Assalam','“And upon you be peace”, the reply to salam.'),
('03_mashaallah','mashallah-boy-sticker','MashaAllah','“What Allah has willed”. For good news.'),
('04_alhamdulillah','alhamdulillah-boy-sticker','Alhamdulillah','“All praise is for Allah”.'),
('05_subhanallah','subhanallah-boy-sticker','SubhanAllah','“Glory be to Allah”.'),
('06_jazakallah','jazakallah-khair-boy-sticker','JazakAllahu Khairan','“May Allah reward you with good”. A better thank-you.'),
('07_koimasla','koi-masla-nahi-sticker','Koi masla nahi','“No problem”.'),
('08_bhoolgaya','bhool-gaya-sticker','Oho! Bhool gaya','“Oh, I forgot!”'),
('09_namaz','namaz-ka-waqt-sticker','Namaz ka waqt ho gaya','“It is time for prayer”.'),
('10_sabaq','sabaq-yaad-sticker','Sabaq yaad ho gaya','“I have learnt my lesson”. For Hifz and Quran classes.'),
('11_dua','duaon-mein-yaad-sticker','Duaon mein yaad rakhna','“Remember me in your prayers”.'),
('12_dekho','ye-kya-sticker','Are! Ye kya?','“Hey, what is this?”')]
W = [('01_salam','assalamu-alaikum-calligraphy-sticker','Assalamu Alaikum','“Peace be upon you”.'),
('02_walaikum','walaikum-assalam-calligraphy-sticker','Wa Alaikum Assalam','The reply to salam.'),
('03_bismillah','bismillah-sticker','Bismillah','“In the name of Allah”. Before starting something.'),
('04_alhamdulillah','alhamdulillah-sticker','Alhamdulillah','“All praise is for Allah”.'),
('05_subhanallah','subhanallah-sticker','SubhanAllah','“Glory be to Allah”.'),
('06_allahuakbar','allahu-akbar-sticker','Allahu Akbar','“Allah is the Greatest”.'),
('07_mashaallah','mashallah-sticker','MashaAllah','“What Allah has willed”.'),
('08_inshaallah','inshallah-sticker','InshaAllah','“If Allah wills”. For plans and promises.'),
('09_jazakallah','jazakallah-khair-sticker','JazakAllahu Khairan','“May Allah reward you with good”.'),
('10_barakallah','barakallah-sticker','BarakAllahu Feek','“May Allah bless you”.'),
('11_astaghfirullah','astaghfirullah-sticker','Astaghfirullah','“I seek forgiveness from Allah”.'),
('12_ameen','ameen-sticker','Ameen','“O Allah, accept”. After a dua.'),
('13_inna_lillah','inna-lillahi-sticker','Inna Lillahi','“To Allah we belong and to Him we return”. For condolence.'),
('14_jumma','jumma-mubarak-sticker','Jumma Mubarak','“Blessed Friday”.'),
('15_ramadan','ramadan-mubarak-calligraphy-sticker','Ramadan Mubarak','“Blessed Ramadan”.'),
('16_eid','eid-mubarak-sticker','Eid Mubarak','“Blessed Eid”.'),
('17_allahhafiz','allah-hafiz-sticker','Allah Hafiz','“May Allah protect you”. For goodbye.')]
ld = []
def grid(folder, rows, kind):
    out = ''
    for f, n, t, m in rows:
        im = Image.open(SRC / folder / (f + '.webp')).convert('RGBA'); im.save(OUT / (n + '.png'), optimize=True)
        im.save(OUT / (n + '.webp'), quality=88, method=6)
        alt = f'{t} sticker for WhatsApp, {kind}'
        out += f'<figure class="stk"><img src="{S}{n}.webp" alt="{html.escape(alt)}" width="512" height="512" loading="lazy" decoding="async"><figcaption><strong>{t}</strong><span>{m}</span></figcaption><a class="stk-dl" href="{S}{n}.png" download="{n}.png" aria-label="Download {html.escape(t)} sticker">Download</a></figure>'
        ld.append({"@type": "ImageObject", "contentUrl": f"{B}{S}{n}.png", "thumbnailUrl": f"{B}{S}{n}.webp", "name": f"{t} sticker", "caption": m, "creator": {"@type": "Organization", "name": "UsamaBuilds"}, "creditText": "Islamic World Pro", "copyrightNotice": "UsamaBuilds"})
    return f'<div class="stk-grid">{out}</div>'
g1, g2, g3 = grid('ramadan', RAM, 'Ramadan sticker in Urdu and Arabic'), grid('bacha', BOY, 'cartoon Muslim boy with Urdu text'), grid('lafz', W, 'gold Arabic calligraphy')
# share picture 1200x630
pic = Image.new('RGB', (1200, 630), '#0c3a28')
for i, (d, f) in enumerate([('ramadan','01_ramadan'),('bacha','01_salam'),('ramadan','03_kareem'),('ramadan','04_sehri'),('lafz','04_alhamdulillah'),('ramadan','12_eid'),('ramadan','09_laylah'),('bacha','03_mashaallah')]):
    im = Image.open(SRC / d / (f + '.webp')).convert('RGBA').resize((270, 270), Image.LANCZOS); pic.paste(im, (36 + (i % 4) * 286, 30 + (i // 4) * 300), im)
pic.save(OUT / 'islamic-stickers-for-whatsapp.jpg', quality=88)
css = '<style>.article-body .stk-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(158px,1fr));gap:14px;margin:0 0 26px}.article-body .stk{margin:0;padding:12px;border:1px solid rgba(212,175,55,.35);border-radius:16px;display:flex;flex-direction:column;text-align:center}.article-body .stk img{width:100%;height:auto;border-radius:12px;background:#12402d;padding:8px;box-sizing:border-box}.article-body .stk figcaption{flex:1;padding:10px 2px;font-size:.86rem;line-height:1.5}.article-body .stk figcaption strong,.article-body .stk figcaption span{display:block}.article-body .stk figcaption strong{font-size:.95rem}.article-body a.stk-dl{display:block;padding:10px 8px;border-radius:10px;background:#0f6b43;color:#fff!important;text-decoration:none!important;font-weight:700;font-size:.9rem}.article-body a.stk-dl:hover{background:#0b5535}</style>'
body = css + f'''
<div class="answer-box"><p><strong>In short:</strong> this page has <strong>41 free Islamic stickers</strong>: 12 Ramadan stickers, 12 of a cartoon Muslim boy with Urdu text, and 17 Islamic words in gold calligraphy. Tap <em>Download</em> under a sticker, then in WhatsApp open <em>Stickers</em>, tap <em>Create</em>, choose the picture and send. No app and no sign-up needed.</p></div>
<p>Jump to: <a href="#ramadan-stickers">Ramadan stickers</a> · <a href="#urdu-stickers">Urdu stickers</a> · <a href="#calligraphy-stickers">Arabic calligraphy stickers</a> · <a href="#how-to-add">How to add them to WhatsApp</a> · <a href="#roman-urdu">Roman Urdu</a></p>

<h2 id="ramadan-stickers">Ramadan stickers for WhatsApp (Ramzan stickers)</h2>
<p>Twelve <strong>Ramadan stickers</strong> that follow the month, from the crescent to Eid: Chand Mubarak, Ramadan Mubarak, Sehri, Iftar, Taraweeh, Laylatul Qadr and Eid Mubarak. Ramadan 2027 is expected to begin around <strong>Monday 8 February 2027</strong>, subject to moon sighting; see <a href="/blog/ramadan-2027-start-date">when Ramadan 2027 starts</a>.</p>
{g1}
<p>The words are chosen from what the month is about. Allah describes Ramadan as the month in which the Qur'an was sent down (<a href="/quran/al-baqarah#a185">Qur'an 2:185</a>), and says that the Night of Decree is better than a thousand months (<a href="/quran/al-qadr#a3">Qur'an 97:3</a>). For the right words at Sehri and Iftar, open the <a href="/ramadan-duas">Ramadan duas</a>, and for today's times use the <a href="/prayer-times">Sehri and Iftar timetable for your city</a>.</p>

<h2 id="urdu-stickers">Urdu Islamic stickers: the little Muslim boy</h2>
<p>Everyday replies in Urdu, with a friendly boy in a white cap. They suit family groups, Qur'an class groups and children: salam and its reply, MashaAllah, JazakAllah, “time for prayer” and “remember me in your prayers”.</p>
{g2}

<h2 id="calligraphy-stickers">Islamic words in Arabic calligraphy</h2>
<p>No figures here, only words in gold on coloured plates. Choose this set if you prefer <strong>Islamic stickers without pictures of people</strong>. It includes <strong>Jumma Mubarak</strong>, <strong>Alhamdulillah</strong>, <strong>Assalamu Alaikum</strong> and <strong>Eid Mubarak</strong> stickers.</p>
{g3}

<h2 id="how-to-add">How to add these Islamic stickers to WhatsApp</h2>
<p>WhatsApp can turn any picture on your phone into a sticker. Button names can differ a little between versions, so update WhatsApp first if you do not see <em>Create</em>.</p>
<h3>On Android</h3>
<ol>
<li>Tap <strong>Download</strong> under the sticker you like. The picture is saved on your phone, usually in the Downloads folder or album.</li>
<li>Open a chat in WhatsApp, tap the emoji or sticker button and choose <strong>Stickers</strong>.</li>
<li>Tap <strong>Create</strong> and choose the picture you saved.</li>
<li>Keep the shape as it is, or trim it, then tap <strong>Send</strong>.</li>
<li>Tap the sticker you sent and add it to your favourites or to a sticker pack, so that it is ready next time.</li>
</ol>
<h3>On iPhone</h3>
<ol>
<li>Tap <strong>Download</strong>. If the picture opens instead, press and hold it and choose <strong>Save to Photos</strong>. If it went to the Files app, open it there and use Share, then <strong>Save Image</strong>.</li>
<li>In a WhatsApp chat, tap the sticker button and then <strong>Create</strong>.</li>
<li>Choose the picture from Photos and send it.</li>
</ol>
<h3>One tap from the Islamic World Pro app</h3>
<p>We are adding a <strong>Stickers</strong> screen to the Android app, where a whole pack goes into WhatsApp with one button and some of the boy's stickers also speak. It is <strong>not in the current version yet</strong>; it is planned for the next update. Until then, the downloads on this page work on every phone. The app itself is free and has no ads: <a href="https://play.google.com/store/apps/details?id=com.aurevia.islamicworld" target="_blank" rel="noopener">Islamic World Pro on Google Play</a>.</p>

<h2>When to send which sticker</h2>
<table>
<tr><th>Moment</th><th>Sticker</th></tr>
<tr><td>Starting a chat</td><td>Assalamu Alaikum</td></tr>
<tr><td>Someone greets you</td><td>Wa Alaikum Assalam</td></tr>
<tr><td>Good news, a new baby, an exam passed</td><td>MashaAllah, Alhamdulillah, BarakAllahu Feek</td></tr>
<tr><td>Someone helps you</td><td>JazakAllahu Khairan</td></tr>
<tr><td>Making a plan</td><td>InshaAllah</td></tr>
<tr><td>News of a death or a loss</td><td>Inna Lillahi, followed by a personal message</td></tr>
<tr><td>Friday</td><td>Jumma Mubarak</td></tr>
<tr><td>Ramadan</td><td>Chand Mubarak, Ramadan Mubarak, Sehri, Iftar Mubarak, Taraweeh</td></tr>
<tr><td>Eid</td><td>Eid Mubarak</td></tr>
</table>

<h2>A little adab (good manners) with Islamic stickers</h2>
<ul>
<li><strong>Answer salam properly.</strong> Allah tells us to answer a greeting with one that is better, or at least its equal (<a href="/quran/an-nisa#a86">Qur'an 4:86</a>). A sticker is a warm extra; writing or saying the reply as well is the safer habit.</li>
<li><strong>Greet widely.</strong> When asked which part of Islam is best, the Prophet ﷺ mentioned feeding people and greeting those you know and those you do not (<a href="/hadith/sahih-bukhari/12">Sahih al-Bukhari 12</a>).</li>
<li><strong>Treat the name of Allah with respect.</strong> Avoid placing these words beside jokes, insults or unsuitable pictures.</li>
<li><strong>Do not spam.</strong> One sincere greeting is nicer than ten stickers in a busy group.</li>
<li><strong>In grief, add your own words.</strong> A sticker alone can feel cold when someone has lost a loved one.</li>
</ul>
<p>Greetings such as “Ramadan Mubarak” and “Jumma Mubarak” are kind wishes. They are not special acts of worship with a fixed wording, so there is no need to feel that you missed something if you did not send one.</p>

<h2 id="roman-urdu">Islamic stickers WhatsApp par kaise lagayein? (Roman Urdu)</h2>
<div lang="ur-Latn">
<p>Is page par <strong>41 muft Islamic stickers</strong> hain: Ramzan stickers, Urdu stickers aur Arabic calligraphy stickers.</p>
<ol>
<li>Jo sticker pasand aaye us ke neeche <strong>Download</strong> dabayein.</li>
<li>WhatsApp mein koi chat kholein, sticker wala button dabayein, phir <strong>Create</strong>.</li>
<li>Download ki hui tasveer chunein aur bhej dein.</li>
<li>Bheje hue sticker par tap karein aur favourites mein shamil kar lein.</li>
</ol>
<p><strong>Ramzan Mubarak sticker</strong>, <strong>Sehri aur Iftar sticker</strong>, <strong>Jumma Mubarak sticker</strong> aur <strong>Eid Mubarak sticker</strong> sab isi page par hain. Sehri aur Iftar ke auqaat ke liye <a href="/prayer-times">apna shehar</a> dekhein.</p>
</div>

<h2>Can I use these stickers freely?</h2>
<p>Yes, for personal chats, family, mosque and class groups, on WhatsApp or any other messenger. They were made for Islamic World Pro by UsamaBuilds. Please do not sell them or put them into another app as your own.</p>
<h2>More for Ramadan 2027</h2>
<ul>
<li><a href="/blog/ramadan-calendar-2027">Ramadan calendar 2027 with Sehri and Iftar times</a></li>
<li><a href="/ramadan-duas">Ramadan duas in Arabic, Urdu and English</a></li>
<li><a href="/laylatul-qadr">Laylatul Qadr: the signs, the nights and the dua</a></li>
<li><a href="/daily-posts">Daily Islamic pictures to share</a></li>
</ul>
'''
faq = [["Are these Islamic stickers free?", "Yes. All 41 stickers on this page are free to download and share in personal chats and groups. There is no sign-up and no payment."],
["How do I add Islamic stickers to WhatsApp?", "Download the sticker picture, open a WhatsApp chat, open Stickers, tap Create, choose the picture and send it. Tap the sent sticker to save it to your favourites."],
["Where can I get Ramadan stickers for WhatsApp in 2027?", "On this page: 12 Ramadan stickers including Ramadan Mubarak, Chand Mubarak, Sehri, Iftar Mubarak, Taraweeh, Laylatul Qadr and Eid Mubarak. They have no year printed on them, so you can use them every Ramadan."],
["Do these stickers work on iPhone?", "Yes. Save the picture to Photos, then use Create in the WhatsApp sticker screen. The one-tap sticker screen planned for the Islamic World Pro app is for Android first."],
["Are there Islamic stickers in Urdu?", "Yes. The boy's stickers and most of the Ramadan stickers are written in Urdu, for example “duaon mein yaad rakhna” (remember me in your prayers) and “namaz ka waqt ho gaya” (it is time for prayer)."],
["Is there a set without pictures of people?", "Yes. The 17 calligraphy stickers contain only words, such as Bismillah, Alhamdulillah and Jumma Mubarak, and six of the Ramadan stickers are also words only."],
["Should I reply to salam with a sticker?", "It is better to write or say the reply too. The Qur'an (4:86) tells us to answer a greeting with one that is better or equal, so use the sticker as an addition. For a ruling, ask a local scholar."]]
a = dict(slug='islamic-stickers-for-whatsapp', tag='Stickers', title='Islamic Stickers for WhatsApp: 41 Free Ramadan, Urdu and Arabic Stickers',
 seo_title='Islamic Stickers for WhatsApp – Free Ramadan Stickers',
 desc='41 free Islamic stickers for WhatsApp: Ramadan Mubarak, Jumma Mubarak, Eid, salam and MashaAllah in Urdu and Arabic. Download and send, no app needed.',
 keywords='islamic stickers, islamic stickers for whatsapp, ramadan stickers, ramadan stickers for whatsapp, ramzan stickers, ramzan mubarak stickers, ramadan mubarak sticker, jumma mubarak sticker, eid mubarak stickers, muslim stickers, urdu islamic stickers, arabic stickers, assalamu alaikum sticker, alhamdulillah sticker, mashallah sticker, islamic whatsapp stickers free download',
 minutes=7, icon='<path d="M20 12V6a3 3 0 0 0-3-3H6a3 3 0 0 0-3 3v12a3 3 0 0 0 3 3h6z"/><path d="M12 21v-5a4 4 0 0 1 4-4h4"/><path d="M8 9h.01M14 9h.01"/>',
 image=S + 'islamic-stickers-for-whatsapp.jpg',
 lead='Free Islamic stickers for WhatsApp that you can download today: Ramadan Mubarak, Sehri and Iftar, Jumma Mubarak, Eid Mubarak, salam and everyday words in Urdu and Arabic, with the meaning of each one and simple steps to add them.',
 body=body, faq=faq, ld=[{"@context": "https://schema.org", "@type": "ImageGallery", "name": "Islamic stickers for WhatsApp", "url": f"{B}/blog/islamic-stickers-for-whatsapp", "image": ld}])
json.dump(a, open(pathlib.Path(__file__).with_suffix('.json'), 'w'), ensure_ascii=False, indent=1)
print('ok', len(ld), len(a['desc']), len(a['seo_title']))
