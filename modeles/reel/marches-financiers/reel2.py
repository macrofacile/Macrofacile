import sys, math, json
sys.argv = ['x', '#FFB3C7', 'reel']
exec(open('content.py').read())
TOTAL = 46.5
CSS2 = CSS + f"""
body{{background:{TH}}}
.r{{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:F;color:{K};background:{TH}}}
.ab{{position:absolute;left:0;right:0;display:flex;flex-direction:column;align-items:center}}
.ttl{{font-weight:700;font-size:56px;line-height:1.22;text-align:center;margin:0}}
.pill2{{border:5px solid {K};border-radius:30px;box-shadow:0 10px 0 {K};padding:14px 40px 22px;font-weight:700;font-size:54px;line-height:1;white-space:nowrap}}
.rw{{width:940px;box-sizing:border-box;border:5px solid {K};border-radius:30px;box-shadow:0 10px 0 {K};padding:32px 32px;display:flex;align-items:center;gap:30px;font-weight:600;font-size:52px;line-height:1.15}}
.rw .ic{{width:120px;height:120px}}
.bub{{position:absolute;left:478px;top:1440px;background:#fff;border:6px solid {K};border-radius:34px;box-shadow:0 10px 0 {K};padding:24px 36px 30px;font-weight:600;font-size:44px;line-height:1.18;max-width:520px}}
.bub:before{{content:"";position:absolute;left:-30px;top:58px;border-top:20px solid transparent;border-bottom:20px solid transparent;border-right:30px solid {K}}}
.bub:after{{content:"";position:absolute;left:-20px;top:62px;border-top:16px solid transparent;border-bottom:16px solid transparent;border-right:24px solid #fff}}
@keyframes fin{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes fout{{from{{opacity:1}}to{{opacity:0}}}}
@keyframes pop{{0%{{transform:scale(0) rotate(var(--r,0deg))}}70%{{transform:scale(1.08) rotate(var(--r,0deg))}}100%{{transform:scale(1) rotate(var(--r,0deg))}}}}
@keyframes up{{0%{{transform:translateY(50px) rotate(var(--r,0deg));opacity:0}}100%{{transform:translateY(0) rotate(var(--r,0deg));opacity:1}}}}
@keyframes sway{{0%{{transform:rotate(-2deg) translateY(0)}}100%{{transform:rotate(2deg) translateY(-6px)}}}}
@keyframes wob{{0%{{transform:rotate(-3deg)}}100%{{transform:rotate(1deg)}}}}
@keyframes talk{{0%,49.9%{{opacity:1}}50%,100%{{opacity:0}}}}
@keyframes cross{{0%{{transform:translate(0,0);opacity:0}}10%{{opacity:1}}50%{{transform:translate(calc(var(--dx) / 2),-50px)}}90%{{opacity:1}}100%{{transform:translate(var(--dx),0);opacity:0}}}}
@keyframes drop{{0%{{transform:translateY(-120px);opacity:0}}20%{{opacity:1}}80%{{opacity:1}}100%{{transform:translateY(110px);opacity:0}}}}
@keyframes cross2{{0%{{transform:translate(0,0);opacity:0}}15%{{opacity:1}}85%{{opacity:1}}100%{{transform:translate(var(--dx),0);opacity:0}}}}
@keyframes draw{{to{{stroke-dashoffset:0}}}}
@keyframes slide{{0%{{transform:translate(0,0)}}100%{{transform:translate(var(--dx),var(--dy))}}}}
@keyframes swing{{0%{{transform:rotate(-70deg)}}60%{{transform:rotate(var(--a))}}75%{{transform:rotate(calc(var(--a) - 8deg))}}100%{{transform:rotate(var(--a))}}}}
"""
EZ = 'cubic-bezier(.2,.8,.3,1)'
def span(t0, t1, f=.4):
    return f'animation:fin {f}s {t0}s both,fout {f}s {t1-f}s forwards;'
def popa(t, kind='pop', dur=.55, extra=''):
    return f'style="animation:{kind} {dur}s {t}s both {EZ};{extra}"'
def S(inner, vb, w=980):
    return f'<svg width="{w}" viewBox="{vb}" fill="none" stroke="{K}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round" overflow="visible">{inner}</svg>'
def gpop(t, inner, kind='pop', dur=.55):
    return f'<g style="transform-box:fill-box;transform-origin:center;animation:{kind} {dur}s {t}s both {EZ}">{inner}</g>'
def drawpath(t, path, col=K, sw=10, L=1600, dur=1.2):
    return f'<path d="{path}" stroke="{col}" stroke-width="{sw}" style="stroke-dasharray:{L};stroke-dashoffset:{L};animation:draw {dur}s {t}s both ease-out"/>'

scenes, bubbles = [], []
def scene(t0, t1, title, body, top=500):
    scenes.append(f'<div class="ab" style="top:{top}px;gap:70px;{span(t0, t1)}"><p class="ttl">{title}</p>{body}</div>')
def bubble(t0, t1, txt):
    bubbles.append((t0, t1, txt))

# 0 intro
scenes.append(f'''<div class="ab" style="top:610px;gap:120px;{span(0, 4.5)}">
<div {popa(.2)[:-1]};background:#fff;border:6px solid {K};border-radius:40px;box-shadow:0 14px 0 {K};padding:26px 46px 38px;font-weight:700;font-size:66px;line-height:1;white-space:nowrap;--r:-2deg">LES MARCHÉS FINANCIERS</div>
<div {popa(.6)[:-1]};background:#FF6B6B;color:#fff;border:5px solid {K};border-radius:28px;box-shadow:0 12px 0 {K};padding:20px 44px 30px;font-weight:500;font-size:50px;line-height:1;--r:2deg">Ça marche comment ?</div></div>''')
bubble(1.0, 2.6, 'Facile, tu vas voir !')
bubble(2.7, 4.4, 'On va voir ça<br>ensemble !')

# illustrations
def stall(x, y, goods):
    aw = ''.join(f'<path d="M{x-260+i*65} {y-170} h65 v60 a32.5 32.5 0 0 1 -65 0 Z" fill="{"#FF6B6B" if i%2==0 else "#fff"}"/>' for i in range(8))
    return (f'<path d="M{x-240} {y-170} V{y+160} M{x+240} {y-170} V{y+160}" stroke-width="12"/>' + aw
            + f'<rect x="{x-280} " y="{y+20}" width="560" height="130" rx="14" fill="#C98B55"/><path d="M{x-280} {y+60} H{x+280}" stroke-width="5"/>' + goods)
def apple(x, y):
    return (f'<path d="M{x} {y-18} C{x-10} {y-28} {x-30} {y-24} {x-30} {y} C{x-30} {y+22} {x-14} {y+30} {x} {y+24} C{x+14} {y+30} {x+30} {y+22} {x+30} {y} C{x+30} {y-24} {x+10} {y-28} {x} {y-18} Z" fill="#E5484D" stroke-width="5"/>'
            f'<path d="M{x} {y-18} C{x} {y-26} {x+2} {y-32} {x+6} {y-36}" stroke-width="5"/><path d="M{x+6} {y-30} C{x+16} {y-42} {x+28} {y-36} {x+28} {y-30} C{x+20} {y-24} {x+10} {y-26} {x+6} {y-30} Z" fill="#7FCB6B" stroke-width="4"/>'
            f'<ellipse cx="{x-14}" cy="{y-6}" rx="5" ry="8" fill="#fff" stroke="none" opacity=".7"/>')
def carrot(x, y, r=0):
    return (f'<g transform="translate({x} {y}) rotate({r})"><path d="M-14 -30 C-18 -34 -26 -52 -22 -56 C-14 -52 -8 -40 -6 -32 M0 -32 C0 -44 2 -58 8 -60 C12 -50 8 -40 6 -32 M10 -30 C16 -40 26 -50 30 -46 C28 -38 20 -32 14 -28" fill="#7FCB6B" stroke-width="4"/>'
            '<path d="M-18 -30 C-10 -36 10 -36 18 -30 C14 0 6 30 0 44 C-6 30 -14 0 -18 -30 Z" fill="#FF9F43" stroke-width="5"/><path d="M-10 -10 H-2 M4 6 H10 M-6 20 H0" stroke-width="4"/></g>')
def banana(x, y, r=0):
    return (f'<g transform="translate({x} {y}) rotate({r}) scale(1.35)"><path d="M-40 -12 C-30 20 30 24 44 -14 C30 4 -22 6 -40 -12 Z" fill="#FFD84D" stroke-width="5"/>'
            '<path d="M44 -14 L50 -22" stroke-width="7"/><path d="M-40 -12 L-44 -8" stroke-width="6"/></g>')
def crate(x):
    return (f'<rect x="{x-70}" y="300" width="140" height="56" rx="8" fill="#E0B07A" stroke-width="5"/>'
            f'<path d="M{x-70} 328 H{x+70}" stroke-width="4"/><path d="M{x-40} 300 V356 M{x+40} 300 V356" stroke-width="3" opacity=".5"/>')
fruits = (apple(225, 282) + apple(285, 282) + apple(255, 258)
          + carrot(410, 285, -20) + carrot(450, 280, 0) + carrot(490, 285, 20)
          + banana(622, 288, -8) + banana(628, 266, -14)
          + crate(255) + crate(450) + crate(635))
money = (''.join(coin(250 + k*44, 405 - (k%2)*30, 1.3) for k in range(4))
         + '<g transform="translate(560 380) rotate(-6)"><rect x="-70" y="-46" width="140" height="92" rx="8" fill="#FFFBF0"/><rect x="-58" y="-34" width="116" height="68" rx="4" stroke="#D9B26A" stroke-width="3"/></g>'
         + note(650, 400, '€', .9))
def piggy(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="110" ry="80" fill="#FF9EB5"/><path d="M-50 -60 L-30 -110 L-5 -70" fill="#FF9EB5"/>'
            '<ellipse cx="110" cy="0" rx="26" ry="32" fill="#FF9EB5"/><circle cx="104" cy="-8" r="5" fill="#121212"/><circle cx="116" cy="10" r="5" fill="#121212"/>'
            '<circle cx="50" cy="-22" r="9" fill="#121212"/><rect x="-30" y="-82" width="60" height="12" rx="6" fill="#121212"/>'
            '<path d="M-60 70 V100 M-20 74 V104 M30 74 V104 M70 68 V98" stroke-width="16"/></g>')
def piggy2(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">'
      '<path d="M-118 10 C-150 0 -150 -40 -126 -44" stroke-width="7"/>'
      '<rect x="-80" y="50" width="38" height="60" rx="14" fill="#FF8FAB"/><rect x="40" y="50" width="38" height="60" rx="14" fill="#FF8FAB"/>'
      '<path d="M-120 0 C-120 -70 -60 -100 0 -100 C70 -100 125 -70 125 -10 C125 50 70 80 0 80 C-70 80 -120 60 -120 0 Z" fill="#FFB0C4"/>'
      '<path d="M40 -92 L66 -138 L86 -82" fill="#FF8FAB"/>'
      '<ellipse cx="138" cy="-6" rx="30" ry="36" fill="#FF8FAB"/><ellipse cx="130" cy="-16" rx="5" ry="8" fill="#121212" stroke="none"/><ellipse cx="146" cy="6" rx="5" ry="8" fill="#121212" stroke="none"/>'
      '<circle cx="78" cy="-36" r="9" fill="#121212" stroke="none"/><ellipse cx="80" cy="4" rx="16" ry="9" fill="#FF7A9A" stroke="none"/>'
      '<rect x="-36" y="-108" width="72" height="16" rx="8" fill="#121212" stroke="none"/>'
      '<path d="M-70 -50 C-60 -70 -40 -78 -20 -80" stroke="#fff" stroke-width="10" opacity=".7"/></g>')
factory = ('<rect x="0" y="110" width="260" height="170" rx="10" fill="#fff"/><path d="M0 110 L60 60 V110 L120 60 V110 L180 60 V110" fill="#CDE6FF"/>'
           '<rect x="200" y="10" width="44" height="100" fill="#C9D2DE"/><rect x="30" y="150" width="56" height="48" rx="6" fill="#CDE6FF"/><rect x="120" y="150" width="56" height="48" rx="6" fill="#CDE6FF"/><rect x="190" y="200" width="50" height="80" rx="6" fill="#FFD166"/>')

# 1 un marché
scene(4.5, 10.5, 'Un marché, c’est un endroit<br>où on achète et on vend…',
      S(gpop(4.9, stall(450, 290, fruits), 'up', .7), '0 0 900 480', 860)
      + f'<div class="pill2" {popa(6.4)[:-1]};background:{GP};--r:-2deg">des fruits, des légumes…</div>')
bubble(6.9, 10.3, 'Jusque-là,<br>facile !')

# 2 marché financier
scene(10.5, 16.5, 'Un marché financier,<br>c’est pareil…',
      S(gpop(10.9, stall(450, 290, money), 'up', .7), '0 0 900 480', 860)
      + f'<div class="pill2" {popa(12.3)[:-1]};background:{Y};--r:-2deg">mais on y échange de l’argent</div>')
bubble(12.9, 16.3, 'Pas de pommes<br>ici !')

# 3 ceux qui ont besoin
scene(16.5, 22.5, 'D’un côté : ceux qui<br>ont besoin d’argent',
      S(gpop(16.9, f'<g transform="translate(70 90)">{factory}</g>') + gpop(17.5, bank_building(650, 230, 1.2, 'ÉTAT')), '0 0 900 400', 860)
      + f'<div class="pill2" {popa(18.6)[:-1]};background:{BP};--r:-2deg">les entreprises, l’État</div>')
bubble(19.2, 22.3, 'Pour grandir ou<br>pour construire')

# 4 ceux qui ont de l'argent
drops = ''.join(f'<g style="animation:drop .9s {23.6 + k*0.7}s both ease-in">{coin(450, 60, 1.5)}</g>' for k in range(4))
scene(22.5, 28.5, 'De l’autre : ceux qui ont<br>de l’argent de côté',
      S(drops + gpop(22.9, piggy2(440, 300, 1.35)), '0 0 900 460', 880)
      + f'<div class="pill2" {popa(24.6)[:-1]};background:{OP};--r:-2deg">les épargnants</div>')
bubble(25.3, 28.3, 'Leur argent<br>dort…')

# 5 l'échange : argent contre action
share = ('<g transform="translate(0 0)"><rect x="-46" y="-32" width="92" height="64" rx="8" fill="#FFFBF0"/>'
         '<rect x="-36" y="-22" width="72" height="44" rx="4" stroke="#D9B26A" stroke-width="3"/></g>')
movers = ''.join(f'<g style="animation:cross2 1.3s {29.6 + k*0.5}s both ease-in-out;--dx:290px">{coin(310, 150, 1.1)}</g>' for k in range(3))
backs = ''.join(f'<g style="animation:cross2 1.3s {31.2 + k*0.6}s both ease-in-out;--dx:-290px"><g transform="translate(600 300)">{share}</g></g>' for k in range(2))
top = ('<path d="M290 150 H590" stroke="#2FB36B" stroke-width="10"/><path d="M580 126 L620 150 L580 174 Z" fill="#2FB36B" stroke="#2FB36B"/>'
       + T(455, 104, 'de l’argent', 42, '#1E8C50'))
bot = ('<path d="M620 300 H320" stroke="#7FA7E8" stroke-width="10"/><path d="M330 276 L290 300 L330 324 Z" fill="#7FA7E8" stroke="#7FA7E8"/>'
       + T(455, 376, 'une action', 42, '#3B6FC9'))
people = (piggy2(140, 230, .72) + T(140, 420, 'l’épargnant', 36)
          + f'<g transform="translate(650 100)">{factory}</g>' + T(780, 420, 'l’entreprise', 36))
scene(28.5, 34.5, 'Le marché financier, c’est là<br>où ils font un échange',
      S(gpop(28.9, people) + gpop(29.4, top) + movers + gpop(31.0, bot) + backs, '0 0 920 440', 980)
      + f'<div class="pill2" {popa(32.0)[:-1]};background:{GP};--r:-2deg;font-size:46px;white-space:normal;text-align:center;line-height:1.15">l’entreprise grandit,<br>l’épargnant touche des dividendes</div>')
bubble(32.5, 34.3, 'Une part de<br>ses bénéfices !')

# 6 à retenir
rows = [('banque', 'Un endroit où on<br>échange de l’argent', BP), ('main', 'Les entreprises et l’État<br>y trouvent de l’argent', OP), ('tirelire', 'Les épargnants<br>y placent le leur', GP)]
body = ''.join(f'<div class="rw" {popa(35.0 + k*1.1, "up", .6)[:-1]};background:{bg}">{ic(i)}<div>{t}</div></div>' for k, (i, t, bg) in enumerate(rows))
scenes.append(f'<div class="ab" style="top:500px;gap:40px;{span(34.5, 41)}"><p class="ttl" style="margin-bottom:20px">Ce qu’il faut retenir</p>{body}</div>')
bubble(38.6, 40.8, 'Et voilà,<br>c’est tout !')

# 7 fin
scenes.append(f'''<div class="ab" style="top:520px;gap:0;{span(41, TOTAL + .5)}">
<img src="../logo.png" style="width:620px;animation:pop .6s 41.2s both {EZ}">
<p class="ttl" style="font-size:64px;margin-top:70px">La suite sur le compte</p>
<p style="margin:16px 0 0;font-weight:400;font-size:40px">Quiz + lexique gratuits sur</p>
<div style="margin-top:40px;background:{K};color:#fff;border-radius:999px;padding:22px 56px 32px;font-weight:700;font-size:56px;--r:-2deg;animation:pop .55s 41.8s both {EZ}">macrofacile.fr</div></div>''')
bubble(42.2, 45.8, 'À tout de suite !')

logo = f'<div style="position:absolute;left:0;right:0;top:120px;display:flex;justify-content:center;{span(-1, 41.0)}"><img src="../logo.png" style="width:440px;animation:wob 2.6s 0s infinite alternate ease-in-out"></div>'
bub = ''.join(f'<div class="bub" style="animation:pop .35s {a}s both {EZ},fout .2s {b-.2}s forwards;transform-origin:0 70px">{t}</div>' for a, b, t in bubbles)
talk = ''.join(f'<div style="position:absolute;inset:0;{span(a + .1, b - .1, .01)}"><img src="prof_open.png" style="position:absolute;left:0;top:0;animation:talk .32s {a}s infinite"></div>' for a, b, t in bubbles)
prof = f'<div style="position:absolute;left:100px;top:1525px;width:372px;height:395px;transform-origin:150px 395px;animation:sway 1.8s 0s infinite alternate ease-in-out"><img src="prof.png" style="position:absolute;left:0;top:0">{talk}</div>'
html = f'<!doctype html><meta charset="utf-8"><style>{CSS2}</style><div class="r">{logo}{"".join(scenes)}{prof}{bub}</div>'
open('reel/full.html', 'w').write(html)
json.dump({'total': TOTAL}, open('reel/meta.json', 'w'))
