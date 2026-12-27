#!/usr/bin/env python3
"""Génère les pages statiques lisibles par Google (1 page par série + lexique),
le sitemap.xml et le robots.txt. Données : /home/claude/seo-data.json (dump du site)."""
import json, os, sys, html, datetime
DST = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/macrofacile'
D = json.load(open('/home/claude/seo-data.json', encoding='utf8'))
BASE = 'https://macrofacile.fr'
TODAY = datetime.date.today().isoformat()
E = lambda s: html.escape(str(s), quote=True)
import re
EX = lambda s: re.sub(r'^\s*Ex\.?\s*:\s*', '', s or '')

TITLES = {
 'pib': 'Le PIB expliqué simplement',
 'demande': 'La demande expliquée simplement',
 'monnaie': 'La monnaie expliquée simplement',
 'croissance': 'Relancer ou freiner l’économie, expliqué simplement',
 'banques': 'Les banques expliquées simplement',
 'salaires': 'Les salaires expliqués simplement',
 'inflation': 'L’inflation expliquée simplement',
 'paysriches': 'Pourquoi certains pays sont riches ? Explication simple',
 'progres': 'Le progrès technique expliqué simplement',
 'iaemploi': 'L’IA va-t-elle voler nos emplois ? Explication simple',
 'marches': 'Les marchés financiers expliqués simplement',
 'epargne': 'Dépenser ou épargner : ce qui décide nos dépenses, expliqué simplement',
}
SERIES = D['SERIES']; SLUG = D['SLUG']; SCOL = D['SCOL']; LT = D['LEXTHEME']
LEX = D['LEXIQUE']; QZ = {q['id']: q for q in D['Q']}
ORDER = list(reversed(SERIES))  # ordre d'apprentissage

CSS = """
*{box-sizing:border-box}body{margin:0;background:#FFF8EC;color:#121212;font-family:Fredoka,system-ui,sans-serif;line-height:1.5}
a{color:inherit}.w{max-width:760px;margin:0 auto;padding:28px 18px 60px}
.top{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:28px}
.logo{display:inline-block;background:#121212;color:#FFD166;font-weight:700;font-size:22px;text-decoration:none;padding:6px 14px 8px;border-radius:12px;transform:rotate(-3deg)}
.logo span{color:#fff}.top nav a{font-weight:600;margin-left:14px;text-decoration:none}
.hd{border:3px solid #121212;border-radius:26px;box-shadow:5px 7px 0 #121212;padding:26px 22px}
.tag{display:inline-block;background:#fff;border:2px solid #121212;border-radius:999px;padding:2px 12px 4px;font-weight:600;font-size:15px}
h1{font-size:36px;line-height:1.15;margin:14px 0 8px}h2{font-size:24px;margin:0 0 6px}
.lead{font-size:18px;margin:0}
.part{background:#fff;border:2.5px solid #121212;border-radius:20px;padding:18px 20px;margin-top:20px}
.part .n{font-weight:700;font-size:14px;text-transform:uppercase;color:#555}
.k{margin-top:10px;background:#FFD166;border:2px solid #121212;border-radius:12px;padding:8px 12px;font-weight:600}
.cta{display:flex;flex-wrap:wrap;gap:12px;margin:26px 0}
.btn{display:inline-block;text-decoration:none;font-weight:700;border:2.5px solid #121212;border-radius:999px;padding:10px 20px 12px;box-shadow:3px 4px 0 #121212;background:#fff}
.btn.p{background:#121212;color:#fff}
dl{margin:0}dt{font-weight:700;font-size:19px;margin-top:16px}dd{margin:2px 0 0}dd i{color:#555}
details{background:#fff;border:2px solid #121212;border-radius:14px;padding:10px 14px;margin-top:10px}summary{font-weight:600;cursor:pointer}
.more{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px}.more a{text-decoration:none;font-weight:600;border:2px solid #121212;border-radius:999px;padding:6px 14px 8px}
footer{margin-top:40px;font-size:14px;color:#555}
"""

def page(path, title, desc, body, extra_ld=None):
    url = BASE + path
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": "Macro facile !", "url": BASE + "/"}]
    if extra_ld: ld.append(extra_ld)
    out = f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)} | Macro facile !</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:type" content="article"><meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/og-image.png"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#121212">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fredoka:wght@400;500;600;700&display=swap">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head><body><div class="w">
<div class="top"><a class="logo" href="/">Macro <span>facile !</span></a><nav><a href="/#series">Séries</a><a href="/#quiz">Quiz</a><a href="/lexique/">Lexique</a></nav></div>
{body}
<footer>Macro facile ! · Comprendre l’économie simplement · <a href="https://www.instagram.com/macrofacile/">Instagram @macrofacile</a><br>Contenu pédagogique, pas de conseil en investissement.</footer>
</div></body></html>
"""
    d = DST + path
    os.makedirs(d, exist_ok=True)
    open(d + 'index.html', 'w', encoding='utf8').write(out)

def desc_for(s):
    t = f"{s['tag']} {s['parts'][0]['d']}"
    t = t if len(t) < 140 else t[:137].rsplit(' ', 1)[0] + '…'
    return t + " Quiz gratuit inclus."

paths = ['/']
for s in ORDER:
    sid = s['id']; slug = SLUG.get(sid, sid); col = SCOL.get(sid, '#FFD166'); path = f'/{slug}/'
    parts = ''.join(f"""<section class="part"><div class="n">{'Bonus' if p['n']=='Bonus' else 'Partie ' + E(p['n'])}</div><h2>{E(p['t'])}</h2><p>{E(p['d'])}</p><div class="k">À retenir : {E(p['k'])}</div></section>""" for p in s['parts'])
    words = [w for w in LEX if LT.get(w['w']) == sid]
    lex = ''
    if words:
        lex = '<h2 style="margin-top:34px">Les mots à connaître</h2><dl>' + ''.join(
            f"<dt>{E(w['w'])}</dt><dd>{E(w['def'])}" + (f"<br><i>Exemple : {E(EX(w['ex']))}</i>" if w.get('ex') else '') + "</dd>" for w in words) + '</dl>'
    q = QZ.get(s.get('quiz'))
    qa = ''; faq = None
    if q:
        qs = q['questions'][:3]
        qa = '<h2 style="margin-top:34px">3 questions pour te tester</h2>' + ''.join(
            f"<details><summary>{E(x['q'])}</summary><p><b>Réponse : {E(x['o'][x['a']])}</b><br>{E(x.get('e',''))}</p></details>" for x in qs)
        faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": x['q'], "acceptedAnswer": {"@type": "Answer", "text": x['o'][x['a']] + '. ' + x.get('e', '')}} for x in qs]}
    i = ORDER.index(s)
    others = ''.join(f'<a href="/{SLUG.get(o["id"],o["id"])}/" style="background:{SCOL.get(o["id"],"#fff")}">{E(o["title"])}</a>' for o in ORDER if o is not s)
    nxt = ORDER[i + 1] if i + 1 < len(ORDER) else None
    body = f"""<header class="hd" style="background:{col}"><span class="tag">{E(s['tag'])}</span><h1>{E(TITLES.get(sid, s['title']))}</h1><p class="lead">{E(s['sub'])}, avec des exemples simples.</p></header>
{parts}
<div class="cta"><a class="btn p" href="/#quiz-{slug}">Faire le quiz (10 questions) →</a><a class="btn" href="/#{slug}">Voir la série sur le site</a>{f'<a class="btn" href="/{SLUG.get(nxt["id"],nxt["id"])}/">Série suivante : {E(nxt["title"])} →</a>' if nxt else ''}</div>
{lex}{qa}
<h2 style="margin-top:34px">Les autres séries</h2><div class="more">{others}</div>"""
    page(path, TITLES.get(sid, s['title']), desc_for(s), body, faq)
    paths.append(path)

# lexique
items = sorted(LEX, key=lambda w: w['w'].lower().replace('é', 'e').replace('É', 'E'))
dl = ''.join(f"<dt id=\"{E(w['w'])}\">{E(w['w'])}</dt><dd>{E(w['def'])}" + (f"<br><i>Exemple : {E(EX(w['ex']))}</i>" if w.get('ex') else '') +
             (f" <a href=\"/{SLUG.get(LT[w['w']],LT[w['w']])}/\">→ la série</a>" if LT.get(w['w']) else '') + "</dd>" for w in items)
body = f"""<header class="hd" style="background:#C9F2DF"><span class="tag">{len(items)} mots</span><h1>Lexique de l’économie : définitions simples</h1><p class="lead">Les mots de l’économie expliqués en une phrase, avec un exemple concret.</p></header>
<div style="margin-top:18px"><dl>{dl}</dl></div>"""
page('/lexique/', 'Lexique de l’économie : définitions simples', f'{len(items)} mots de l’économie expliqués simplement : PIB, inflation, BCE, taux d’intérêt, dette… avec des exemples concrets.', body)
paths.append('/lexique/')

sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
    f'  <url><loc>{BASE}{p}</loc><lastmod>{TODAY}</lastmod></url>\n' for p in paths) + '</urlset>\n'
open(DST + '/sitemap.xml', 'w').write(sm)
open(DST + '/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nDisallow: /modeles/\nDisallow: /archives/\n\nSitemap: {BASE}/sitemap.xml\n')
print(len(paths), 'pages')
