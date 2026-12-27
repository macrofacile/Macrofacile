import sys, math, json
sys.argv = ['x', '#9EE6E0', 'reel']
exec(open('content.py').read())
TOTAL = 52.5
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
@keyframes bob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-14px)}}}}
@keyframes wig{{0%,100%{{transform:rotate(-6deg)}}50%{{transform:rotate(6deg)}}}}
@keyframes puff{{0%{{transform:translate(0,0) scale(.5);opacity:0}}20%{{opacity:.9}}100%{{transform:translate(30px,-110px) scale(1.4);opacity:0}}}}
@keyframes pdown{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(18px)}}}}
@keyframes jit{{0%,100%{{transform:rotate(50deg)}}50%{{transform:rotate(60deg)}}}}
@keyframes coindrop{{0%{{transform:translateY(-120px);opacity:0}}25%{{opacity:1}}85%{{opacity:1}}100%{{transform:translateY(40px);opacity:0}}}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
@keyframes grow{{from{{transform:scaleY(.15)}}to{{transform:scaleY(1)}}}}
@keyframes belt{{from{{transform:translateX(0)}}to{{transform:translateX(300px)}}}}
@keyframes dash{{to{{stroke-dashoffset:-60}}}}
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
def scene(t0, t1, title, body, top=470):
    scenes.append(f'<div class="ab" style="top:{top}px;gap:46px;{span(t0, t1)}"><p class="ttl">{title}</p>{body}</div>')
def bubble(t0, t1, txt):
    bubbles.append((t0, t1, txt))

# 0 intro
scenes.append(f'''<div class="ab" style="top:610px;gap:120px;{span(0, 5.0)}">
<div {popa(.2)[:-1]};background:#fff;border:6px solid {K};border-radius:40px;box-shadow:0 14px 0 {K};padding:26px 46px 38px;font-weight:700;font-size:66px;line-height:1;white-space:nowrap;--r:-2deg">DÉPENSER OU ÉPARGNER</div>
<div {popa(.6)[:-1]};background:#FF6B6B;color:#fff;border:5px solid {K};border-radius:28px;box-shadow:0 12px 0 {K};padding:20px 44px 30px;font-weight:500;font-size:50px;line-height:1;--r:2deg">Pourquoi on dépense ?</div></div>''')
bubble(1.0, 2.6, 'Facile, tu vas voir !')
bubble(2.7, 4.8, 'On va voir ça<br>ensemble !')


# ======= bibliothèque d'illustrations (style pro) =======
def mv(inner, kind, dur, delay=0, origin='center', extra=''):
    return f'<g style="transform-box:fill-box;transform-origin:{origin};animation:{kind} {dur}s {delay}s infinite ease-in-out;{extra}">{inner}</g>'
def sh(cx, cy, rx, ry=14): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#121212" opacity=".10" stroke="none"/>'
def hl(d): return f'<path d="{d}" stroke="#fff" stroke-width="8" opacity=".75" fill="none"/>'
def stage(svg, bg='#fff'):
    return f'<div style="background:{bg};border:6px solid {K};border-radius:46px;box-shadow:0 14px 0 {K};padding:26px 20px;width:920px;box-sizing:border-box;display:flex;justify-content:center">{svg}</div>'
def pills(t, *items):
    return '<div style="display:flex;gap:28px;justify-content:center">' + ''.join(f'<div class="pill2" {popa(t + k*0.5)[:-1]};background:{bg};font-size:40px;--r:{-1.5 if k == 0 else 1.5}deg">{txt}</div>' for k, (txt, bg) in enumerate(items)) + '</div>'
def flowline(d, t, col='#121212'):
    return f'<path d="{d}" stroke="{col}" stroke-width="8" stroke-dasharray="18 12" style="animation:dash 1s {t}s infinite linear"/>'
def head_arrow(x, y, rot):
    return f'<path d="M0 -16 L28 0 L0 16 Z" fill="#121212" transform="translate({x} {y}) rotate({rot})"/>'
def banknote(x, y, w=300, h=150, txt='SALAIRE'):
    return (f'<g transform="translate({x} {y})">{sh(0, h/2+22, w/2)}<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="16" fill="#8FD9A8"/>'
            f'<rect x="{-w/2+16}" y="{-h/2+16}" width="{w-32}" height="{h-32}" rx="10" fill="none" stroke="#2E8B57" stroke-width="4"/>'
            f'<circle cx="0" cy="0" r="{h*0.28}" fill="#fff" stroke-width="5"/>' + T(0, h*0.11, '€', h*0.3)
            + T(-w/2+60, -h/2+48, txt, 22, '#1F6B43') + hl(f'M{-w/2+26} {h/2-30} H{-w/2+90}') + '</g>')
def coin_side(x, y, r=46):
    return (f'<rect x="{x-r}" y="{y-12}" width="{2*r}" height="24" fill="#E8B23A" stroke-width="5"/>'
            f'<ellipse cx="{x}" cy="{y+12}" rx="{r}" ry="{r*0.32}" fill="#E8B23A"/><ellipse cx="{x}" cy="{y-12}" rx="{r}" ry="{r*0.32}" fill="#FFD166"/>'
            f'<ellipse cx="{x}" cy="{y-12}" rx="{r*0.6}" ry="{r*0.18}" fill="none" stroke="#C99A2E" stroke-width="4"/>')
def coin_face(x, y, r=34):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFD166"/><circle cx="{x}" cy="{y}" r="{r*0.68}" fill="none" stroke="#C99A2E" stroke-width="4"/>' + T(x, y + r*0.32, '€', r*0.9) + f'<path d="M{x-r*0.55} {y-r*0.35} q{r*0.2} {-r*0.3} {r*0.5} {-r*0.4}" stroke="#fff" stroke-width="5" opacity=".8" fill="none"/>'
def bag2(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">{sh(0, 118, 110)}'
            '<path d="M-30 -60 L10 -120 L24 -112 L-12 -56" fill="#F5D08A"/>'
            '<circle cx="34" cy="-62" r="30" fill="#FF6B6B"/><path d="M34 -92 q6 -16 18 -20" stroke-width="5"/>'
            '<path d="M-90 -50 H90 L104 110 H-104 Z" fill="#FFB0C4"/><path d="M-40 -50 C-40 -110 40 -110 40 -50" stroke-width="9" fill="none"/>'
            '<path d="M-90 -50 H90 L94 -16 H-94 Z" fill="#FF8FAB"/>' + hl('M-70 0 V80') + '</g>')
def jar(x, y, s=1, t0=0, n=6):
    coins = ''.join(f'<g style="animation:pop .4s {t0 + k*0.35}s both cubic-bezier(.2,.8,.3,1);transform-box:fill-box;transform-origin:center">{coin_side(0, 96 - k*24, 62)}</g>' for k in range(n))
    return (f'<g transform="translate({x} {y}) scale({s})">{sh(0, 132, 110)}<rect x="-62" y="-150" width="124" height="34" rx="10" fill="#C98B55"/>'
            f'{coins}<path d="M-80 -116 H80 C96 -116 100 -100 100 -84 V100 C100 120 86 130 66 130 H-66 C-86 130 -100 120 -100 100 V-84 C-100 -100 -96 -116 -80 -116 Z" fill="#CFEFFF" fill-opacity=".45"/>'
            + hl('M-74 -80 V80') + '</g>')
def cart2(x, y, s=1):
    grid = ''.join(f'<path d="M{-70 + i*30} -40 L{-60 + i*28} 30" stroke-width="4"/>' for i in range(6)) + '<path d="M-82 -6 H104" stroke-width="4"/>'
    return (f'<g transform="translate({x} {y}) scale({s})">{sh(10, 92, 120)}'
            '<rect x="-60" y="-110" width="48" height="66" rx="8" fill="#FFD166"/><circle cx="16" cy="-74" r="30" fill="#FF6B6B"/><rect x="50" y="-120" width="34" height="76" rx="8" fill="#7FDDB5"/>'
            '<path d="M-130 -70 H-100 L-74 30 H96 L116 -40 H-86" stroke-width="10" fill="#fff" fill-opacity=".6"/>' + grid
            + '<circle cx="-46" cy="66" r="18" fill="#2B2D42"/><circle cx="74" cy="66" r="18" fill="#2B2D42"/><path d="M-74 30 L-80 46 H96" stroke-width="8"/></g>')
def gift2(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">{sh(0, 96, 100)}<rect x="-74" y="-20" width="148" height="110" rx="10" fill="#B9A6FF"/>'
            '<rect x="-86" y="-56" width="172" height="40" rx="8" fill="#CDBEFF"/><rect x="-14" y="-56" width="28" height="146" fill="#FFD166"/>'
            '<path d="M0 -56 C-22 -100 -70 -92 -46 -56 Z M0 -56 C22 -100 70 -92 46 -56 Z" fill="#FFD166"/>' + hl('M-58 0 V70') + '</g>')
def months(x, y, t0):
    lab = 'JFMAMJJASOND'
    return ''.join(f'<g style="animation:pop .3s {t0 + i*0.15}s both cubic-bezier(.2,.8,.3,1);transform-box:fill-box;transform-origin:center"><rect x="{x + (i%6)*62}" y="{y + (i//6)*92}" width="52" height="80" rx="10" fill="#fff"/>' + T(x + (i%6)*62 + 26, y + (i//6)*92 + 28, lab[i], 22) + coin_face(x + (i%6)*62 + 26, y + (i//6)*92 + 56, 16) + '</g>' for i in range(12))
def conveyor(t0):
    boxes = ''.join(f'<g style="animation:belt 3s {t0 + k}s infinite linear"><rect x="{170 - k*100}" y="190" width="70" height="60" rx="6" fill="#F5C27A"/><path d="M{170 - k*100} 210 H{240 - k*100}" stroke-width="4"/></g>' for k in range(3))
    return ('<rect x="80" y="250" width="560" height="34" rx="17" fill="#8A93A6"/>'
            + ''.join(f'<circle cx="{110 + i*70}" cy="267" r="12" fill="#C9D2DE" stroke-width="4"/>' for i in range(8))
            + '<defs><clipPath id="belt"><rect x="160" y="150" width="480" height="110"/></clipPath></defs>'
            + f'<g clip-path="url(#belt)">{boxes}</g>'
            + '<rect x="20" y="70" width="170" height="214" rx="16" fill="#7FDDB5"/><rect x="44" y="100" width="90" height="60" rx="8" fill="#CDE6FF"/>'
            + f'<g style="transform-origin:130px 220px;animation:spin 3s 0s infinite linear">{gearp(130, 220, 34)}</g>'
            + '<circle cx="160" cy="125" r="10" fill="#FF6B6B"/>')
def gearp(x, y, r):
    import math
    pts = []
    for i in range(20):
        a = math.radians(i*18); rr = r if (i//1) % 2 == 0 else r*0.75
        pts.append(f'{x+rr*math.cos(a):.1f} {y+rr*math.sin(a):.1f}')
    return f'<path d="M{" L".join(pts)} Z" fill="#C9D2DE" stroke-width="5"/><circle cx="{x}" cy="{y}" r="{r*0.3:.0f}" fill="#fff"/>'
def thermo(x, y, t0):
    return (f'<g transform="translate({x} {y})">{sh(0, 210, 70)}<rect x="-30" y="-180" width="60" height="330" rx="30" fill="#fff"/>'
            f'<rect x="-14" y="-150" width="28" height="300" rx="14" fill="#FF6B6B" style="transform-box:fill-box;transform-origin:bottom;animation:grow 2.2s {t0}s both cubic-bezier(.3,.7,.3,1)" stroke="none"/>'
            '<circle cx="0" cy="170" r="50" fill="#FF6B6B"/>' + ''.join(f'<path d="M30 {-140 + i*50} H50" stroke-width="5"/>' for i in range(6))
            + T(110, -130, '5 %', 44, '#E5484D') + T(110, 120, '2 %', 40, '#2B6E4A') + '</g>')
def blueprint(x, y):
    return (f'<g transform="translate({x} {y})">{sh(0, 150, 150)}<rect x="-150" y="-130" width="300" height="270" rx="12" fill="#5B8DEF"/>'
            '<path d="M-110 70 V-60 L-30 -100 L50 -60 V70 Z M-80 70 V10 H-40 V70 M0 -20 H30 V10 H0 Z" stroke="#fff" stroke-width="5" fill="none"/>'
            '<path d="M80 -90 H120 M80 -60 H120 M80 -30 H120" stroke="#fff" stroke-width="5"/></g>')
def stamp2(x, y, txt, col, rot, t0, fs=42):
    w = len(txt) * fs * 0.62 + 50
    return (f'<g style="animation:pop .4s {t0}s both cubic-bezier(.2,.8,.3,1);transform-box:fill-box;transform-origin:center"><g transform="translate({x} {y}) rotate({rot})">'
            f'<rect x="{-w/2}" y="-40" width="{w}" height="80" rx="12" fill="#fff" stroke="{col}" stroke-width="8"/>' + T(0, fs*0.36, txt, fs, col) + '</g></g>')
def sun2(x, y, r=70):
    rays = ''.join(f'<rect x="{x-8}" y="{y-r-48}" width="16" height="34" rx="8" fill="#FFB020" stroke-width="4" transform="rotate({k*30} {x} {y})"/>' for k in range(12))
    return f'<g style="transform-origin:{x}px {y}px;animation:spin 12s 0s infinite linear">{rays}</g><circle cx="{x}" cy="{y}" r="{r}" fill="#FFD166"/><circle cx="{x-r*0.3}" cy="{y-r*0.3}" r="{r*0.2}" fill="#fff" opacity=".6" stroke="none"/>'
def cloud2(x, y, col='#C9D2DE', s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-120 50 C-160 50 -160 -10 -110 -10 C-110 -70 -20 -80 0 -30 C20 -70 100 -60 100 0 C150 -5 160 50 120 50 Z" fill="{col}"/></g>'
def car2(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">{sh(0, 58, 120)}<path d="M-110 10 L-84 -36 C-78 -46 -70 -50 -58 -50 H40 C52 -50 60 -46 68 -36 L96 6 L116 12 V42 H-116 V16 Z" fill="#FF6B6B"/>'
            '<path d="M-70 -38 H-14 V0 H-90 Z M-2 -38 H44 L70 0 H-2 Z" fill="#CDE6FF"/>' + hl('M-90 24 H40')
            + '<circle cx="-62" cy="44" r="22" fill="#2B2D42"/><circle cx="-62" cy="44" r="8" fill="#C9D2DE"/><circle cx="66" cy="44" r="22" fill="#2B2D42"/><circle cx="66" cy="44" r="8" fill="#C9D2DE"/></g>')
def house2(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">{sh(0, 102, 110)}<rect x="-84" y="-10" width="168" height="110" rx="6" fill="#FFE0B8"/><path d="M-104 0 L0 -90 L104 0 Z" fill="#FF8F6B"/>'
            '<rect x="-20" y="40" width="40" height="60" rx="5" fill="#C98B55"/><rect x="-66" y="18" width="34" height="32" rx="5" fill="#CDE6FF"/><rect x="32" y="18" width="34" height="32" rx="5" fill="#CDE6FF"/></g>')
def safe2(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">{sh(0, 118, 130)}<rect x="-110" y="-100" width="220" height="210" rx="20" fill="#7D8798"/><rect x="-88" y="-78" width="176" height="166" rx="14" fill="#A9B3C4"/>'
            '<circle cx="0" cy="5" r="46" fill="#fff"/><circle cx="0" cy="5" r="8" fill="#121212"/>' + ''.join(f'<path d="M0 -33 V-23" stroke-width="5" transform="rotate({k*45} 0 5)"/>' for k in range(8))
            + '<rect x="72" y="-30" width="14" height="70" rx="7" fill="#C9D2DE"/><rect x="-40" y="-118" width="80" height="16" rx="8" fill="#121212" stroke="none"/></g>')
def crane2(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">{sh(0, 250, 80)}<rect x="-16" y="-60" width="32" height="310" fill="#FFD166"/>'
            + ''.join(f'<path d="M-16 {-40 + i*50} L16 {-10 + i*50}" stroke-width="4"/>' for i in range(6))
            + '<rect x="-90" y="-84" width="300" height="26" fill="#FFD166"/><rect x="-110" y="-80" width="40" height="40" fill="#8A93A6"/>'
            '<g style="transform-origin:170px -58px;animation:wig 2.6s 0s infinite ease-in-out"><path d="M170 -58 V40" stroke-width="5"/><rect x="140" y="40" width="60" height="44" rx="6" fill="#F5C27A"/></g></g>')

L = 7.5
t = 5.0
# 1 le choix
s1 = (banknote(450, 90, 300, 150, 'SALAIRE')
      + flowline('M380 170 C330 215 285 235 252 262', t + 1.2) + head_arrow(252, 262, 140)
      + flowline('M520 170 C570 215 615 235 648 262', t + 1.2) + head_arrow(648, 262, 40)
      + gpop(t + 0.9, mv(bag2(220, 420, .9), 'bob', 2.2)) + gpop(t + 1.3, jar(680, 420, .82, t + 1.6)))
scene(t, t + L, 'Chaque mois, tu as un choix<br>à faire avec ton argent',
      stage(S(gpop(t + .4, s1), '0 0 900 560', 840), '#FFFBF0') + pills(t + 2.4, ('dépenser', '#FFC9D6'), ('mettre de côté', '#CFEFFF')))
bubble(t + 4.0, t + L - .2, 'Mais qu’est-ce<br>qui décide ?')
t += L
# 2 aujourd'hui et demain
left = ''.join(coin_side(230, 420 - k*30, 62) for k in range(3))
right = ''.join(f'<g style="animation:pop .35s {t + 1.6 + k*0.22}s both cubic-bezier(.2,.8,.3,1);transform-box:fill-box;transform-origin:center">{coin_side(650, 420 - k*30, 62)}</g>' for k in range(9))
s2 = (sh(230, 450, 90) + sh(650, 450, 90) + left + right
      + flowline('M330 330 H520', t + 1.0) + head_arrow(540, 330, 0)
      + '<rect x="150" y="470" width="160" height="56" rx="16" fill="#fff" stroke-width="5"/>' + T(230, 509, '2026', 34)
      + '<rect x="570" y="470" width="160" height="56" rx="16" fill="#fff" stroke-width="5"/>' + T(650, 509, '2031', 34))
scene(t, t + L, 'Pour dépenser, tu regardes ton<br>salaire d’aujourd’hui…',
      stage(S(gpop(t + .4, s2), '0 60 900 480', 840), '#F2FBF5') + pills(t + 3.6, ('…et celui de demain', '#BDEFC9')))
bubble(t + 4.3, t + L - .2, 'Tu gagneras plus ?<br>Tu dépenses plus !')
t += L
# 3 pour toujours ou une fois
s3 = ('<rect x="20" y="20" width="420" height="520" rx="30" fill="#E3F7E9"/><rect x="460" y="20" width="420" height="520" rx="30" fill="#F1ECFF"/>'
      + T(230, 76, '+200 € chaque mois', 34) + months(48, 110, t + .8)
      + T(670, 76, 'une prime de 1 000 €', 34) + gpop(t + 1.2, mv(gift2(670, 220, 1.0), 'wig', 1.8))
      + gpop(t + 3.0, mv(cart2(240, 475, .75), 'bob', 1.8)) + gpop(t + 3.5, jar(670, 470, .55, t + 3.8, 4))
      + gpop(t + 2.7, flowline('M230 296 V326', t + 2.8) + head_arrow(230, 328, 90)) + gpop(t + 3.2, flowline('M670 326 V346', t + 3.3) + head_arrow(670, 348, 90)))
scene(t, t + L, 'Gagner plus pour toujours,<br>ou juste une fois ?',
      stage(S(s3, '0 0 900 560', 840), '#fff') + pills(t + 4.2, ('tu dépenses plus', '#BDEFC9'), ('tu épargnes surtout', '#DCD3FF')))
bubble(t + 5.0, t + L - .2, 'Une prime, on en<br>garde une partie !')
t += L
# 4 entreprises : investir
coinsout = ''.join(f'<g style="animation:pop .35s {t + 2.2 + k*0.3}s both cubic-bezier(.2,.8,.3,1);transform-box:fill-box;transform-origin:center">{mv(coin_face(775 + (k%2)*78, 165 + (k//2)*78, 34), "bob", 1.6, k*0.2)}</g>' for k in range(4))
s4 = (conveyor(t + .5) + coinsout + gpop(t + 1.9, flowline('M652 205 H700', t + 2.0) + head_arrow(702, 205, 0)))
scene(t, t + L, 'Les entreprises aussi<br>font ce choix',
      stage(S(gpop(t + .4, s4), '10 55 880 240', 860), '#F2FBF5') + pills(t + 3.0, ('payée aujourd’hui', '#FFE0B8'), ('rentable demain ?', '#BDEFC9')))
bubble(t + 4.6, t + L - .2, 'Elle achète si ça<br>rapporte assez !')
t += L
# 5 emprunter coûte cher
s5 = (thermo(200, 230, t + .8) + blueprint(620, 250) + stamp2(620, 260, 'EN PAUSE', '#E5484D', -10, t + 3.0, 46))
scene(t, t + L, 'Mais quand les taux<br>d’intérêt montent…',
      stage(S(gpop(t + .4, s5), '0 20 900 480', 840), '#FFF4F4') + pills(t + 3.6, ('emprunter coûte plus cher', '#FFC9C9')))
bubble(t + 4.3, t + L - .2, 'Alors les projets<br>attendent !')
t += L
# 6a confiance
s6a = (sun2(160, 150) + cloud2(700, 110, '#fff', .7)
       + gpop(t + 1.2, mv(bag2(130, 430, .7), 'bob', 2.0)) + gpop(t + 1.7, mv(car2(360, 455, .95), 'bob', 2.4, .4)) + gpop(t + 2.2, house2(590, 430, .85))
       + gpop(t + 2.6, crane2(740, 250, .55)))
scene(t, t + L, 'Quand on a confiance<br>en l’avenir…',
      stage(S(gpop(t + .4, s6a), '0 0 900 540', 840), '#FFF3C4') + pills(t + 3.2, ('on dépense', '#FFC9D6'), ('on investit', '#BDEFC9')))
bubble(t + 4.0, t + L - .2, 'Tout va bien ?<br>On se lance !')
t += L
# 6b inquiétude
rain = ''.join(f'<path d="M{300 + k*55} 200 l-10 26" stroke="#5B8DEF" stroke-width="8" style="animation:coindrop 1.2s {t + 0.6 + (k%3)*0.3}s infinite linear"/>' for k in range(7))
coinsin = ''.join(f'<g style="animation:coindrop 1.6s {t + 2.0 + k*0.5}s infinite ease-in">{coin_face(450, 300, 30)}</g>' for k in range(3))
s6b = (cloud2(450, 120, '#8A93A6', 1.4) + rain + '<path d="M560 150 L530 210 H560 L540 270 L610 180 H576 L598 150 Z" fill="#FFD166" style="animation:talk 1.2s ' + str(t + 1) + 's infinite"/>'
       + coinsin + gpop(t + 1.5, safe2(450, 410, .95)))
scene(t, t + L, 'Quand on est inquiet<br>pour l’avenir…',
      stage(S(gpop(t + .4, s6b), '0 0 900 540', 840), '#E3E9F2') + pills(t + 3.2, ('on met de côté', '#CFEFFF'), ('on attend', '#E3E3E3')))
bubble(t + 4.0, t + L - .2, 'Ça sent mauvais ?<br>On attend !')
t += L
# 7 à retenir
rows = [('calend', 'On dépense en pensant<br>aussi à demain', BP), ('usine', 'Une entreprise investit<br>si ça va rapporter', GP), ('graph', 'Confiant → on dépense<br>Inquiet → on épargne', OP)]
body = ''.join(f'<div class="rw" {popa(t + .5 + k*1.2, "up", .6)[:-1]};background:{bg}">{ic(i)}<div>{tx}</div></div>' for k, (i, tx, bg) in enumerate(rows))
scenes.append(f'<div class="ab" style="top:500px;gap:40px;{span(t, t + 7.5)}"><p class="ttl" style="margin-bottom:20px">Ce qu’il faut retenir</p>{body}</div>')
bubble(t + 4.6, t + 7.3, 'Et voilà,<br>c’est tout !')
t += 7.5
END = t
scenes.append(f"""<div class="ab" style="top:520px;gap:0;{span(END, END + 6.5)}">
<img src="../logo.png" style="width:620px;animation:pop .6s {END + .2}s both {EZ}">
<p class="ttl" style="font-size:64px;margin-top:70px">La suite sur le compte</p>
<p style="margin:16px 0 0;font-weight:400;font-size:40px">Quiz + lexique gratuits sur</p>
<div style="margin-top:40px;background:{K};color:#fff;border-radius:999px;padding:22px 56px 32px;font-weight:700;font-size:56px;--r:-2deg;animation:pop .55s {END + .8}s both {EZ}">macrofacile.fr</div></div>""")
bubble(END + 1.2, END + 5.6, 'À tout de suite !')
TOTAL = END + 6.0
logo = f'<div style="position:absolute;left:0;right:0;top:120px;display:flex;justify-content:center;{span(-1, END)}"><img src="../logo.png" style="width:440px;animation:wob 2.6s 0s infinite alternate ease-in-out"></div>'
bub = ''.join(f'<div class="bub" style="animation:pop .35s {a}s both {EZ},fout .2s {b-.2}s forwards;transform-origin:0 70px">{t}</div>' for a, b, t in bubbles)
talk = ''.join(f'<div style="position:absolute;inset:0;{span(a + .1, b - .1, .01)}"><img src="prof_open.png" style="position:absolute;left:0;top:0;animation:talk .32s {a}s infinite"></div>' for a, b, t in bubbles)
prof = f'<div style="position:absolute;left:100px;top:1525px;width:372px;height:395px;transform-origin:150px 395px;animation:sway 1.8s 0s infinite alternate ease-in-out"><img src="prof.png" style="position:absolute;left:0;top:0">{talk}</div>'
html = f'<!doctype html><meta charset="utf-8"><style>{CSS2}</style><div class="r">{logo}{"".join(scenes)}{prof}{bub}</div>'
open('reel/full.html', 'w').write(html)
json.dump({'total': TOTAL}, open('reel/meta.json', 'w'))
