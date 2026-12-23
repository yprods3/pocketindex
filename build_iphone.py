"""Writes iphone/ and he/iphone/: help and privacy pages of the iPhone and iPad version. Run build.py for the other pages."""
import pathlib
from build import CSS, MARK
from privacy_text import MAIL
from iphone_text import PRIVACY, HELP
here = pathlib.Path(__file__).parent
def block(x): return '<ul>' + ''.join(f'<li>{i}</li>' for i in x) + '</ul>' if isinstance(x, tuple) else f'<p>{x}</p>'
for k, folder in (('en', 'iphone'), ('he', 'he/iphone')):
    for texts, sub in ((HELP, ''), (PRIVACY, '/privacy')):
        d, path = texts[k], folder + sub
        up = '../' * (path.count('/') + 1)
        o = 'he' if k == 'en' else 'en'
        other = up + ('he/' if k == 'en' else '') + 'iphone' + sub + '/'
        more = f'<p><a href="privacy/">{d["policy"]}</a></p>' if not sub else ''
        page = f'''<!DOCTYPE html>
<html lang="{k}" dir="{'ltr' if k == 'en' else 'rtl'}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{d['title']}{' · Pocket Index' if sub else ''}</title>
<link rel="icon" href="{up}icon.png"><link rel="alternate" hreflang="{o}" href="{other}">
<style>{CSS.replace('%S', up)}</style>
</head>
<body>
<header><a class="home" href="{'../' if sub else './'}"><b>{MARK}Pocket Index</b></a><a href="{other}" lang="{o}">{'עברית' if k == 'en' else 'English'}</a></header>
<main style="padding:0 max(5vw,20px)"><article class="text"><h1>{d['title']}</h1>
<p class="date">{d['date']}</p><p>{d['ask']} <a href="mailto:{MAIL}">{MAIL}</a></p>{more}
{''.join(f'<h2>{h}</h2>' + ''.join(map(block, b)) for h, b in d['parts'])}</article></main>
</body>
</html>
'''
        p = here / path / 'index.html'
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(page, 'utf8', newline='\n')
