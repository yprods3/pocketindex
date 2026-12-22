"""Writes index.html (English) and he/index.html (Hebrew). Run: python build.py"""
import pathlib
from privacy_text import P, MAIL
T = {
 'en': dict(dir='ltr', up='', other='he/', otherl='עברית', shot='spend-en', shot2='settings-en',
  title='Pocket Index', desc='A private search app for Android. Ask questions about your chats, documents and photos, without the internet.',
  h='Ask your own files.', p='Pocket Index finds answers in the chats, documents and photos you add. Everything stays on your phone.',
  soon='Coming to Google Play', tryit='Free to try. One purchase for everything, no subscription.',
  q='How much did I spend on receipts last month?', alt='Pocket Index answering “How much did I spend” with the total and the two receipts it came from. Sample data.',
  cap='A real screen from the app, with sample data.',
  ask='Ask the way you talk', qs=[('When is my meeting with Dana?','Finds the message and works out the date.'),('How much did I spend last month?','Adds up the receipts and lists each one.'),('Only PDF files','Follow-up questions narrow the last search.'),('Compare October and November','Puts the two side by side.')],
  src='Every answer shows where it came from. Tap it to read the original.',
  priv='It can’t send your data anywhere', privp='The Google Play version has no internet permission, so Android itself blocks it from going online.',
  facts=[('Encrypted','Your index is stored encrypted and opens only with your fingerprint or screen lock.'),('No account','No sign-up, no ads, no analytics.'),('You choose','It reads only what you add or turn on. Delete everything with one button.')],
  add='What you can add', kinds=['WhatsApp and Telegram exports','PDF, Word, Excel, PowerPoint','Photos and screenshots of text','Mail archives','Notes and web pages','Calendar'],
  addp='It reads printed Hebrew and English inside pictures and scans.',
  calm='One search bar. Nothing else in the way.', calmp='Sources, privacy and language live in one side panel. The whole app works in English and Hebrew, right to left included.', alt2='The settings panel of Pocket Index.',
  faq='Good to know', qa=[('Does it use AI?','Finding, adding up and quoting work without a language model. You can add one that runs on the phone for loosely worded questions. Its answers are marked, and can be wrong.'),('Can it read my WhatsApp by itself?','Android doesn’t let apps read each other’s chats. You export a chat from WhatsApp and add it. New messages can be saved from notifications, if you turn that on.'),('Which phones?','Android 9 and later.'),('What if I lose my phone?','Nothing is kept online, so make a password-protected backup file and store it somewhere safe.')],
  foot='WhatsApp, Telegram, Google Play and other names belong to their owners. Pocket Index is not connected to them.', site='This page sets no cookies and has no tracking.'),
 'he': dict(dir='rtl', up='../', other='../', otherl='English', shot='spend-he', shot2='settings-he',
  title='Pocket Index', desc='אפליקציית חיפוש פרטית לאנדרואיד. שואלים שאלות על הצ׳אטים, המסמכים והתמונות שלך, בלי אינטרנט.',
  h='לשאול את הקבצים שלך.', p='Pocket Index מוצאת תשובות בצ׳אטים, במסמכים ובתמונות שהוספת. הכול נשאר בטלפון.',
  soon='בקרוב ב־Google Play', tryit='אפשר לנסות בחינם. רכישה אחת לכל האפשרויות, בלי מנוי.',
  q='כמה הוצאתי על קבלות בחודש שעבר?', alt='Pocket Index עונה על השאלה כמה הוצאתי, עם הסכום ושתי הקבלות שמהן הוא חושב. נתוני דוגמה.',
  cap='מסך אמיתי מהאפליקציה, עם נתוני דוגמה.',
  ask='שואלים כמו שמדברים', qs=[('מתי הפגישה שלי עם דנה?','מוצאת את ההודעה ומחשבת את התאריך.'),('כמה הוצאתי בחודש שעבר?','מסכמת את הקבלות ומציגה כל אחת.'),('רק קבצי PDF','שאלות המשך מצמצמות את החיפוש האחרון.'),('להשוות בין אוקטובר לנובמבר','מציגה את שניהם זה ליד זה.')],
  src='כל תשובה מראה מאיפה היא הגיעה. לחיצה פותחת את המקור.',
  priv='היא לא יכולה לשלוח את המידע שלך', privp='לגרסת Google Play אין הרשאת אינטרנט, ולכן אנדרואיד עצמה חוסמת אותה מלהתחבר לרשת.',
  facts=[('מוצפן','האינדקס נשמר מוצפן, ונפתח רק בטביעת אצבע או בנעילת המסך.'),('בלי חשבון','בלי הרשמה, בלי פרסומות ובלי מעקב.'),('הבחירה שלך','נקרא רק מה שהוספת או הפעלת. אפשר למחוק הכול בלחיצה אחת.')],
  add='מה אפשר להוסיף', kinds=['ייצוא מ־WhatsApp ומ־Telegram','PDF, Word, Excel, PowerPoint','תמונות וצילומי מסך עם טקסט','ארכיוני מייל','פתקים ודפי אינטרנט','יומן'],
  addp='האפליקציה קוראת עברית ואנגלית מודפסות בתוך תמונות וסריקות.',
  calm='שורת חיפוש אחת. שום דבר לא מפריע.', calmp='המקורות, הפרטיות והשפה נמצאים בחלונית צד אחת. כל האפליקציה עובדת בעברית ובאנגלית.', alt2='חלונית ההגדרות של Pocket Index.',
  faq='כדאי לדעת', qa=[('יש בה AI?','חיפוש, סיכום סכומים וציטוט עובדים בלי מודל שפה. אפשר להוסיף מודל שרץ בטלפון, לשאלות בניסוח חופשי. התשובות שלו מסומנות, ועלולות להיות שגויות.'),('היא קוראת לבד את ה־WhatsApp שלי?','אנדרואיד לא מאפשרת לאפליקציות לקרוא צ׳אטים של אפליקציות אחרות. מייצאים צ׳אט מ־WhatsApp ומוסיפים אותו. אפשר גם לשמור הודעות חדשות מתוך ההתראות, אם מפעילים את זה.'),('באילו טלפונים?','אנדרואיד 9 ומעלה.'),('ומה אם הטלפון אבד?','שום דבר לא נשמר ברשת, ולכן כדאי ליצור קובץ גיבוי עם סיסמה ולשמור אותו במקום בטוח.')],
  foot='WhatsApp, Telegram, Google Play ושמות אחרים שייכים לבעליהם. ל־Pocket Index אין קשר אליהם.', site='אין בדף הזה עוגיות או מעקב.'),
}
MARK = '<svg viewBox="22 26 64 56" aria-hidden="true"><path fill="currentColor" d="M32 32.5H68a4 4 0 0 1 0 8H32a4 4 0 0 1 0-8ZM32 48.5H46a4 4 0 0 1 0 8H32a4 4 0 0 1 0-8ZM32 64.5H39a4 4 0 0 1 0 8H32a4 4 0 0 1 0-8ZM66 46.5Q68.8 58.7 81 61.5Q68.8 64.3 66 76.5Q63.2 64.3 51 61.5Q63.2 58.7 66 46.5Z"/></svg>'
CSS = '''@font-face{font-family:Rubik;src:url(%Srubik.ttf);font-weight:300 900;font-display:swap}
:root{color-scheme:light;--ink:#0d0d0d;--soft:#5c5c5c;--pale:#f4f4f4;--line:#e3e3e3}
*{box-sizing:border-box;min-width:0;margin:0}
body{background:#fff;color:var(--ink);font:17px/1.55 Rubik,system-ui,sans-serif;overflow-x:clip}
a{color:inherit}img{max-width:100%;height:auto;display:block}
.band{padding:clamp(48px,7vw,104px) max(5vw,20px)}.in{max-width:1120px;margin:auto}
h1{font-size:clamp(44px,7.4vw,84px);line-height:1;letter-spacing:-.03em;font-weight:600}
h2{font-size:clamp(30px,4.2vw,48px);line-height:1.08;letter-spacing:-.02em;font-weight:600;max-width:18ch;text-wrap:balance}
h3{font-size:20px;font-weight:600}
header{display:flex;justify-content:space-between;align-items:center;padding:14px max(5vw,20px)}
header b{display:flex;align-items:center;gap:10px;font-weight:600}header svg{width:26px}header a{padding:10px 0}
.hero{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:clamp(28px,5vw,80px);align-items:center;padding-top:clamp(20px,3vw,40px)}
.hero p{font-size:clamp(18px,1.7vw,21px);color:var(--soft);max-width:36ch;margin:22px 0 30px}
.bar{display:flex;align-items:center;gap:12px;border:1px solid var(--line);border-radius:36px;padding:7px 7px 7px 24px;box-shadow:0 10px 34px #0000001c;margin-bottom:34px;background:#fff}
[dir=rtl] .bar{padding:7px 24px 7px 7px}.bar span{flex:1;padding-block:8px;line-height:1.3}
.bar i{flex:none;width:50px;height:50px;border-radius:50%;background:var(--ink);display:grid;place-items:center}.bar i svg{width:22px}
.soon{display:inline-block;background:var(--ink);color:#fff;border-radius:28px;padding:14px 26px;font-weight:500}
small{display:block;font-size:15px;color:var(--soft);margin-top:14px}
.phone{border:10px solid var(--ink);border-bottom:0;border-radius:46px 46px 0 0;overflow:hidden;max-width:370px;margin-inline:auto;background:#fff}
.pic{align-self:end;background:var(--pale);border-radius:36px 36px 0 0;padding:44px 28px 0}
.qs{list-style:none;padding:0;margin-top:44px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px 56px}
.qs li{border-top:1px solid var(--ink);padding:18px 0 14px}.qs b{display:block;font-size:clamp(20px,2.2vw,27px);line-height:1.2;font-weight:500;margin-bottom:6px}.qs span,.lead{color:var(--soft)}
.lead{font-size:19px;margin-top:26px;max-width:52ch}
.dark{background:var(--ink);color:#fff}.dark .lead{color:#c9c9c9}.dark h2{font-size:clamp(38px,6vw,72px);max-width:14ch}
.three{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:36px;margin-top:56px}.three p{color:#c9c9c9;margin-top:8px}
.kinds{display:flex;flex-wrap:wrap;gap:12px;list-style:none;padding:0;margin-top:36px}.kinds li{background:var(--pale);border-radius:30px;padding:13px 22px;font-size:18px}
.two{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:clamp(32px,6vw,96px);align-items:center;padding-bottom:0}.two .pic{border-radius:36px 36px 0 0}
.crop{max-height:478px;overflow:hidden}.grey{background:var(--pale)}
dl{margin-top:34px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:34px 56px}dt{font-weight:600;font-size:20px}dd{color:var(--soft);margin-top:6px}
footer{padding:34px max(5vw,20px) 48px;color:var(--soft);font-size:15px}footer p{max-width:1120px;margin:0 auto 6px}
.text{max-width:720px;margin:auto;padding:28px 0 60px}.text h1{font-size:clamp(38px,6vw,60px);margin-bottom:18px}.text h2{font-size:24px;letter-spacing:0;margin:40px 0 10px;max-width:none}.text p,.text ul{margin-bottom:12px}.text ul{padding-inline-start:22px}.text li{margin-bottom:5px}.text .date{color:var(--soft)}header a b{padding:0}header a{text-underline-offset:4px}.home{text-decoration:none}
@media(max-width:760px){.hero,.two,.qs,.three,dl{grid-template-columns:minmax(0,1fr)}.two .pic{order:2}.pic{padding:30px 22px 0}}'''
for k, t in T.items():
    u = t['up']
    li = lambda xs, f: ''.join(f(x) for x in xs)
    html = f'''<!DOCTYPE html>
<html lang="{k}" dir="{t['dir']}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<meta property="og:title" content="{t['title']}"><meta property="og:description" content="{t['desc']}"><meta property="og:image" content="https://yprods3.github.io/pocketindex/share.png"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{u}icon.png"><link rel="alternate" hreflang="{'he' if k == 'en' else 'en'}" href="{t['other']}">
<style>{CSS.replace('%S', u)}</style>
</head>
<body>
<header><b>{MARK}Pocket Index</b><a href="{t['other']}" lang="{'he' if k == 'en' else 'en'}">{t['otherl']}</a></header>
<main>
<section class="band" style="padding-block:0"><div class="in hero">
<div style="padding-block:24px 48px"><h1>{t['h']}</h1><p>{t['p']}</p>
<div class="bar"><span>{t['q']}</span><i><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M6 11l6-6 6 6"/></svg></i></div>
<span class="soon">{t['soon']}</span><small>{t['tryit']}</small></div>
<div class="pic"><div class="phone"><img src="{u}{t['shot']}.webp" width="720" height="926" alt="{t['alt']}"></div></div>
</div></section>
<section class="band"><div class="in"><h2>{t['ask']}</h2><ul class="qs">{li(t['qs'], lambda x: f'<li><b>{x[0]}</b><span>{x[1]}</span></li>')}</ul><p class="lead">{t['src']}</p></div></section>
<section class="band dark"><div class="in"><h2>{t['priv']}</h2><p class="lead">{t['privp']}</p><div class="three">{li(t['facts'], lambda x: f'<div><h3>{x[0]}</h3><p>{x[1]}</p></div>')}</div></div></section>
<section class="band"><div class="in"><h2>{t['add']}</h2><ul class="kinds">{li(t['kinds'], lambda x: f'<li>{x}</li>')}</ul><p class="lead">{t['addp']}</p></div></section>
<section class="band grey" style="padding-bottom:0"><div class="in two"><div class="crop"><div class="phone"><img src="{u}{t['shot2']}.webp" width="720" height="1486" loading="lazy" alt="{t['alt2']}"></div></div><div style="padding-bottom:48px"><h2>{t['calm']}</h2><p class="lead">{t['calmp']}</p></div></div></section>
<section class="band"><div class="in"><h2>{t['faq']}</h2><dl>{li(t['qa'], lambda x: f'<div><dt>{x[0]}</dt><dd>{x[1]}</dd></div>')}</dl></div></section>
</main>
<footer><p><a href="privacy/">{P[k]['title']}</a> · <a href="mailto:{MAIL}">{MAIL}</a></p><p>{t['cap']} {t['site']}</p><p>{t['foot']}</p></footer>
</body>
</html>
'''
    p = pathlib.Path(__file__).parent / ('index.html' if k == 'en' else 'he/index.html')
    p.parent.mkdir(exist_ok=True)
    p.write_text(html, 'utf8', newline='\n')

    d, u2 = P[k], '../' + u
    block = lambda x: '<ul>' + li(x, lambda i: f'<li>{i}</li>') + '</ul>' if isinstance(x, tuple) else f'<p>{x}</p>'
    other = '../he/privacy/' if k == 'en' else '../../privacy/'
    page = f'''<!DOCTYPE html>
<html lang="{k}" dir="{t['dir']}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{d['title']} · Pocket Index</title>
<link rel="icon" href="{u2}icon.png"><link rel="alternate" hreflang="{'he' if k == 'en' else 'en'}" href="{other}">
<style>{CSS.replace('%S', u2)}</style>
</head>
<body>
<header><a class="home" href="../" aria-label="Pocket Index, {d['back']}"><b>{MARK}Pocket Index</b></a><a href="{other}" lang="{'he' if k == 'en' else 'en'}">{t['otherl']}</a></header>
<main style="padding:0 max(5vw,20px)"><article class="text"><h1>{d['title']}</h1>
<p class="date">{d['date']}</p><p>{d['ask']} <a href="mailto:{MAIL}">{MAIL}</a></p>
{li(d['parts'], lambda x: f'<h2>{x[0]}</h2>' + li(x[1], block))}</article></main>
</body>
</html>
'''
    p = p.parent / 'privacy/index.html'
    p.parent.mkdir(exist_ok=True)
    p.write_text(page, 'utf8', newline='\n')
