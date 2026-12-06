# fond lilas
UL = 'text-decoration:underline;text-decoration-color:#FFD166;text-decoration-thickness:10px;text-underline-offset:12px;text-decoration-skip-ink:none'
quizblock = f'<div style="background:{K};color:#fff;border-radius:30px;padding:16px 30px 20px;display:flex;align-items:center;justify-content:space-between;gap:20px;transform:rotate(-1deg)"><div style="display:flex;flex-direction:column;gap:6px"><span style="color:{Y};font-weight:700;font-size:30px">Teste-toi · quiz gratuit</span><span style="font-weight:600;font-size:42px;line-height:1.1">macrofacile.fr</span></div><span style="font-weight:700;font-size:64px;color:{Y}">→</span></div>'
ICON['ecole'] = '<path d="M8 26 L32 12 L56 26"/><rect x="14" y="26" width="36" height="28"/><rect x="27" y="38" width="10" height="16"/>'
ICON['resto'] = '<path d="M18 10 V30 M12 10 V24 c0 4 3 6 6 6 s6 -2 6 -6 V10 M18 30 V54"/><path d="M44 54 V10 c-8 4 -10 14 -10 22 h10"/>'
ICON['virus'] = '<circle cx="32" cy="32" r="14"/><path d="M32 6 V18 M32 46 V58 M6 32 H18 M46 32 H58 M14 14 L22 22 M42 42 L50 50 M50 14 L42 22 M22 42 L14 50"/>'
def down(title, sub, bg):
    return f'<div class="row" style="background:{bg}"><div class="ic" style="background:#FF6B6B"><svg width="56" height="56" viewBox="0 0 64 64" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><path d="M32 12 V50 M18 36 L32 50 L46 36"/></svg></div><div class="rt"><b>{title}</b><span>{sub}</span></div></div>'
def upr(title, sub, bg):
    return down(title, sub, bg).replace('M32 12 V50 M18 36 L32 50 L46 36','M32 52 V14 M18 28 L32 14 L46 28')
def result(txt, bg=Y):
    return f'<p class="big" style="font-size:50px;margin-top:20px"><span class="hl" style="background:{bg}">{txt}</span></p>'
def pedales(w=560):
    return f'''<svg width="{w}" viewBox="0 0 320 170" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<path d="M20 150 H300"/>
<g transform="rotate(-14 95 120)"><rect x="40" y="70" width="110" height="64" rx="14" fill="#CDE6FF"/><text x="95" y="112" text-anchor="middle" font-family="F" font-weight="700" font-size="28" fill="#121212" stroke="none">ÉTAT</text></g>
<path d="M95 135 V150"/>
<g transform="rotate(-14 225 120)"><rect x="170" y="70" width="110" height="64" rx="14" fill="#FFD166"/><text x="225" y="112" text-anchor="middle" font-family="F" font-weight="700" font-size="28" fill="#121212" stroke="none">BCE</text></g>
<path d="M225 135 V150"/></svg>'''

def ill(svg, mt=10, rot=-3):
    return f'<div style="display:flex;justify-content:center;margin-top:{mt}px;transform:rotate({rot}deg)">{svg}</div>'
CAR = '<svg width="{w}" viewBox="0 0 300 140" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"><path d="M20 96 V74 c0-8 6-12 14-14 l30-6 l26-26 c6-6 12-8 20-8 h70 c10 0 16 4 22 12 l20 26 l40 8 c8 2 12 8 12 16 v14 Z" fill="#FF9E9E"/><path d="M98 52 l18-18 h40 v18 Z M168 34 h18 l14 18 h-32 Z" fill="#CDE6FF"/><circle cx="76" cy="100" r="20" fill="#121212"/><circle cx="76" cy="100" r="7" fill="#fff" stroke="none"/><circle cx="226" cy="100" r="20" fill="#121212"/><circle cx="226" cy="100" r="7" fill="#fff" stroke="none"/></svg>'
SCHOOL = '''<svg width="{w}" viewBox="0 0 260 170" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<path d="M130 8 V40"/><path d="M130 10 h30 l-6 9 l6 9 h-30" fill="#FF6B6B" stroke-width="5"/>
<path d="M20 78 L130 40 L240 78" fill="#FFD166"/><rect x="34" y="78" width="192" height="80" fill="#fff"/>
<rect x="56" y="96" width="34" height="28" fill="#CDE6FF" stroke-width="5"/><rect x="170" y="96" width="34" height="28" fill="#CDE6FF" stroke-width="5"/>
<path d="M112 158 V112 h36 V158" fill="#FFE0B8"/><text x="130" y="70" text-anchor="middle" font-family="F" font-weight="700" font-size="20" fill="#121212" stroke="none">ÉCOLE</text>
<path d="M8 158 H252"/></svg>'''
PLATE = '''<svg width="{w}" viewBox="0 0 260 140" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<path d="M40 20 V60 M30 20 V48 c0 8 6 12 10 12 s10 -4 10 -12 V20 M40 60 V124"/>
<circle cx="130" cy="72" r="56" fill="#fff"/><circle cx="130" cy="72" r="38" fill="#FFE0B8" stroke-width="5"/>
<path d="M112 70 c6 -14 30 -14 36 0 c-6 10 -30 10 -36 0 Z" fill="#FF9E9E" stroke-width="5"/><path d="M118 88 h24" stroke="#7FDDB5" stroke-width="8"/>
<path d="M220 124 V20 c-14 8 -18 26 -18 40 h18"/></svg>'''
BANK = '''<svg width="{w}" viewBox="0 0 260 170" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<path d="M20 60 L130 12 L240 60 Z" fill="#FFD166"/><circle cx="130" cy="42" r="14" fill="#fff" stroke-width="5"/><text x="130" y="49" text-anchor="middle" font-family="F" font-weight="700" font-size="20" fill="#121212" stroke="none">€</text>
<rect x="28" y="60" width="204" height="14" fill="#fff"/>
<path d="M50 74 V136 M90 74 V136 M130 74 V136 M170 74 V136 M210 74 V136" stroke-width="10"/>
<rect x="20" y="136" width="220" height="18" fill="#CDE6FF"/></svg>'''
PRICE = '''<svg width="{w}" viewBox="0 0 280 160" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<g transform="rotate(-10 110 90)"><path d="M30 60 L80 30 H190 V130 H80 L30 100 Z" fill="#FFD166"/><circle cx="62" cy="80" r="9" fill="#fff"/>
<text x="138" y="96" text-anchor="middle" font-family="F" font-weight="700" font-size="40" fill="#121212" stroke="none">PRIX</text></g>
<path d="M240 140 V30 M214 56 L240 30 L266 56" stroke="#FF6B6B" stroke-width="12"/></svg>'''
SHOP = '''<svg width="{w}" viewBox="0 0 280 180" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<path d="M20 60 L36 20 H244 L260 60 Z" fill="#FF9E9E"/><path d="M70 20 L60 60 M120 20 L115 60 M160 20 L165 60 M210 20 L220 60" stroke-width="5"/>
<rect x="30" y="60" width="220" height="104" fill="#fff"/><rect x="48" y="80" width="80" height="84" fill="#CDE6FF"/><rect x="150" y="80" width="82" height="60" fill="#CDE6FF"/>
<path d="M150 70 l20 -16 l20 16"/><g transform="rotate(-6 140 120)"><rect x="96" y="104" width="100" height="40" rx="8" fill="#FF6B6B"/>
<text x="146" y="132" text-anchor="middle" font-family="F" font-weight="700" font-size="24" fill="#fff" stroke="none">FERMÉ</text></g>
<path d="M10 164 H270"/></svg>'''
ZERO = '''<svg width="{w}" viewBox="0 0 200 200" fill="none" stroke="#121212" stroke-width="7"><circle cx="100" cy="100" r="86" fill="#FFD166"/><circle cx="100" cy="100" r="64" stroke-width="5"/>
<text x="100" y="124" text-anchor="middle" font-family="F" font-weight="700" font-size="64" fill="#121212" stroke="none">0 %</text></svg>'''

CAS_IC = {
 'ok':  ('#7FDDB5','<path d="M16 34 L28 46 L50 20"/>'),
 'zero':('#FFD166','<circle cx="32" cy="32" r="16"/><path d="M20 46 L44 18"/>'),
 'ko':  ('#FF6B6B','<path d="M32 12 V44 M20 32 L32 44 L44 32"/><path d="M18 54 H46"/>'),
}
def cas(t, a, b, c, bg, ic='ok'):
    col, path = CAS_IC[ic]
    return f'<div class="row" style="background:{bg};gap:26px;padding:20px 30px"><div class="ic" style="background:{col}"><svg width="56" height="56" viewBox="0 0 64 64" fill="none" stroke="#121212" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">{path}</svg></div><div style="display:flex;flex-direction:column;gap:8px"><b style="font-size:44px">{t}</b><span style="font-size:32px;font-weight:500">{a} → {b}<br>→ <b>{c}</b></span></div></div>'
ICON['main'] = '<path d="M8 36 L22 22 L34 30 L46 20 L56 30"/><path d="M8 36 L20 48 L30 40 L40 50 L56 30"/>'
ICON['facile'] = '<circle cx="20" cy="22" r="8"/><circle cx="44" cy="22" r="8"/><path d="M6 52 c0-12 28-12 28 0 M30 52 c0-12 28-12 28 0"/>'
ICON['etoile'] = '<path d="M32 8 L39 25 L57 26 L43 38 L48 56 L32 46 L16 56 L21 38 L7 26 L25 25 Z"/>'
ICON['tag'] = '<path d="M10 30 L30 10 H54 V34 L34 54 Z"/><circle cx="44" cy="20" r="4"/>'
ICON['caddie'] = '<path d="M6 12 H16 L24 42 H50 L56 20 H20"/><circle cx="28" cy="52" r="4"/><circle cx="46" cy="52" r="4"/>'
ICON['coeur'] = '<path d="M32 54 C10 40 8 22 20 16 C27 12 32 20 32 20 C32 20 37 12 44 16 C56 22 54 40 32 54 Z"/>'

HAND = '''<svg width="{w}" viewBox="0 0 320 170" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<circle cx="60" cy="50" r="26" fill="#FFE0B8"/><path d="M20 160 c0-56 80-56 80 0" fill="#CDE6FF"/>
<circle cx="260" cy="50" r="26" fill="#FFE0B8"/><path d="M220 160 c0-56 80-56 80 0" fill="#FFD166"/>
<path d="M96 118 L140 104 L180 104 L224 118" stroke-width="7"/><path d="M134 96 c10-10 42-10 52 0 l-8 18 h-36 Z" fill="#FFE0B8"/>
<text x="160" y="40" text-anchor="middle" font-family="F" font-weight="700" font-size="36" fill="#121212" stroke="none">€ ?</text></svg>'''
SLIP = '''<svg width="{w}" viewBox="0 0 240 200" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<g transform="rotate(-6 120 100)"><rect x="40" y="14" width="160" height="176" rx="12" fill="#fff"/>
<text x="120" y="50" text-anchor="middle" font-family="F" font-weight="700" font-size="20" fill="#121212" stroke="none">FICHE DE PAIE</text>
<path d="M60 72 H180 M60 94 H150 M60 116 H170" stroke-width="5"/><rect x="60" y="140" width="120" height="34" rx="8" fill="#7FDDB5"/>
<text x="120" y="164" text-anchor="middle" font-family="F" font-weight="700" font-size="20" fill="#121212" stroke="none">1 900 €</text></g></svg>'''
SPIRAL = '''<svg width="{w}" viewBox="0 0 300 300" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<path d="M150 40 A110 110 0 0 1 260 150" stroke-width="9"/><path d="M244 130 L260 152 L276 130" stroke-width="9"/>
<path d="M150 260 A110 110 0 0 1 40 150" stroke-width="9"/><path d="M56 170 L40 148 L24 170" stroke-width="9"/>
<rect x="88" y="14" width="124" height="52" rx="14" fill="#FFD166"/><text x="150" y="49" text-anchor="middle" font-family="F" font-weight="700" font-size="24" fill="#121212" stroke="none">salaires ↑</text>
<rect x="100" y="234" width="100" height="52" rx="14" fill="#fff"/><text x="150" y="269" text-anchor="middle" font-family="F" font-weight="700" font-size="24" fill="#121212" stroke="none">prix ↑</text></svg>'''
ROPE = '''<svg width="{w}" viewBox="0 0 400 170" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<circle cx="50" cy="56" r="22" fill="#FFE0B8"/><path d="M20 150 c0-48 60-48 60 0" fill="#CDE6FF"/>
<circle cx="350" cy="56" r="22" fill="#FFE0B8"/><path d="M320 150 c0-48 60-48 60 0" fill="#FFD166"/>
<path d="M80 108 C150 98 250 118 320 108" stroke="#8B5A2B" stroke-width="9"/><path d="M200 88 V128" stroke="#FF6B6B" stroke-width="8"/>
<text x="50" y="24" text-anchor="middle" font-family="F" font-weight="700" font-size="18" fill="#121212" stroke="none">salariés</text>
<text x="350" y="24" text-anchor="middle" font-family="F" font-weight="700" font-size="18" fill="#121212" stroke="none">entreprises</text></svg>'''
FLOW = '''<svg width="{w}" viewBox="0 0 400 200" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<rect x="120" y="50" width="160" height="100" rx="18" fill="#fff"/><text x="200" y="96" text-anchor="middle" font-family="F" font-weight="700" font-size="24" fill="#121212" stroke="none">au</text><text x="200" y="124" text-anchor="middle" font-family="F" font-weight="700" font-size="24" fill="#121212" stroke="none">chômage</text>
<path d="M20 70 H104 M90 58 L104 70 L90 82" stroke="#FF6B6B" stroke-width="8"/><text x="58" y="50" text-anchor="middle" font-family="F" font-weight="600" font-size="17" fill="#121212" stroke="none">perd un job</text>
<path d="M296 130 H380 M366 118 L380 130 L366 142" stroke="#2BB673" stroke-width="8"/><text x="340" y="170" text-anchor="middle" font-family="F" font-weight="600" font-size="17" fill="#121212" stroke="none">trouve un job</text></svg>'''


_ppl=lambda x,y,c,s=1: f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="-26" r="12" fill="#FFE0B8"/><path d="M-18 14 c0-30 36-30 36 0" fill="{c}"/></g>'
CROWD = '<svg width="{w}" viewBox="0 0 440 130" fill="none" stroke="#121212" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">' + ''.join(_ppl(24+i*36,100,'#CDE6FF',0.85) for i in range(6)).replace('{','{{').replace('}','}}') + '<path d="M236 70 H262" stroke-width="5"/><text x="249" y="60" text-anchor="middle" font-family="F" font-weight="700" font-size="22" fill="#121212" stroke="none">vs</text>' + _ppl(360,100,'#FFD166',1.4).replace('{','{{').replace('}','}}') + '<path d="M392 20 L398 34 L412 35 L401 44 L405 58 L392 50 L379 58 L383 44 L372 35 L386 34 Z" fill="#FFD166" stroke-width="4"/></svg>'
GRID = '<svg width="{w}" viewBox="0 0 520 120" fill="none" stroke="#121212" stroke-width="4" stroke-linejoin="round">' + ''.join(_ppl(26+(i%13)*38,52+(i//13)*58,'#FFD166' if i in (5,19) else '#fff',0.7) for i in range(26)).replace('{','{{').replace('}','}}') + '</svg>'
SCALE = '''<svg width="{w}" viewBox="0 0 400 190" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<path d="M200 30 V170 M150 176 H250"/><g transform="rotate(-10 200 40)"><path d="M60 40 H340"/><path d="M80 40 L50 100 H110 Z" fill="#CDE6FF"/><path d="M320 40 L290 100 H350 Z" fill="#FFD166"/></g>
<text x="62" y="150" text-anchor="middle" font-family="F" font-weight="700" font-size="20" fill="#121212" stroke="none">salarié</text>
<text x="336" y="104" text-anchor="middle" font-family="F" font-weight="700" font-size="20" fill="#121212" stroke="none">entreprise</text><circle cx="200" cy="30" r="10" fill="#fff"/></svg>'''
MONEYUP = '<svg width="{w}" viewBox="0 0 300 170" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">' + ''.join(f'<ellipse cx="110" cy="{y}" rx="50" ry="15" fill="#FFD166"/><path d="M60 {y} v14 a50 15 0 0 0 100 0 v-14"/>' for y in (140,116,92,68)).replace('{','{{').replace('}','}}') + '<text x="110" y="74" text-anchor="middle" font-family="F" font-weight="700" font-size="22" fill="#121212" stroke="none">€</text><path d="M230 150 V40 M204 66 L230 40 L256 66" stroke="#2BB673" stroke-width="12"/></svg>'

BAGUETTE = '''<svg width="{w}" viewBox="0 0 360 150" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<g transform="rotate(-10 150 80)"><path d="M30 90 C30 60 260 40 280 60 C300 80 70 120 40 112 C32 110 30 100 30 90 Z" fill="#F4C27A"/><path d="M90 76 L110 92 M140 68 L160 84 M190 62 L210 78" stroke-width="5"/></g>
<g transform="rotate(8 300 50)"><rect x="252" y="20" width="96" height="48" rx="10" fill="#fff"/><text x="300" y="53" text-anchor="middle" font-family="F" font-weight="700" font-size="24" fill="#121212" stroke="none">1,25 €</text></g></svg>'''
CART = '''<svg width="{w}" viewBox="0 0 330 170" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<rect x="78" y="22" width="34" height="40" rx="6" fill="#FF9E9E"/><rect x="120" y="14" width="30" height="48" rx="6" fill="#7FDDB5"/><circle cx="182" cy="40" r="20" fill="#FFD166"/>
<path d="M10 22 H36 L48 56"/><path d="M48 56 H252 L228 122 H66 Z" fill="#fff"/><path d="M66 122 L60 136 H220"/>
<circle cx="88" cy="150" r="13" fill="#fff"/><circle cx="198" cy="150" r="13" fill="#fff"/>
<path d="M286 132 V78 H268 L296 40 L324 78 H306 V132 Z" fill="#FF6B6B"/></svg>'''
MARGIN = '''<svg width="{w}" viewBox="0 0 420 160" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<rect x="30" y="100" width="120" height="50" rx="8" fill="#CDE6FF"/><rect x="30" y="20" width="120" height="80" rx="8" fill="#FF9E9E"/>
<text x="90" y="66" text-anchor="middle" font-family="F" font-weight="700" font-size="20" fill="#121212" stroke="none">marge</text><text x="90" y="132" text-anchor="middle" font-family="F" font-weight="700" font-size="20" fill="#121212" stroke="none">coûts</text>
<rect x="270" y="100" width="120" height="50" rx="8" fill="#CDE6FF"/><rect x="270" y="76" width="120" height="24" rx="6" fill="#7FDDB5"/>
<text x="330" y="132" text-anchor="middle" font-family="F" font-weight="700" font-size="20" fill="#121212" stroke="none">coûts</text><text x="330" y="66" text-anchor="middle" font-family="F" font-weight="700" font-size="18" fill="#121212" stroke="none">petite marge</text>
<text x="210" y="100" text-anchor="middle" font-family="F" font-weight="700" font-size="26" fill="#121212" stroke="none">vs</text></svg>'''

CAS_IC['no'] = ('#FF6B6B','<path d="M20 20 L44 44 M44 20 L20 44"/>')
def okrow(title, sub, bg, kind='ok'):
    col, path = CAS_IC[kind]
    return f'<div class="row" style="background:{bg}"><div class="ic" style="background:{col}"><svg width="56" height="56" viewBox="0 0 64 64" fill="none" stroke="#121212" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">{path}</svg></div><div class="rt"><b>{title}</b><span>{sub}</span></div></div>'
def harrow(x, y, c='#121212'):
    return f'<path d="M{x} {y-9} H{x+26} V{y-22} L{x+50} {y} L{x+26} {y+22} V{y+9} H{x} Z" fill="{c}"/>'
T = lambda x,y,txt,fs=24,fill='#121212': f'<text x="{x}" y="{y}" text-anchor="middle" font-family="F" font-weight="700" font-size="{fs}" fill="{fill}" stroke="none">{txt}</text>'
WHEAT = lambda cx: (f'<path d="M{cx} 236 V74"/><path d="M{cx} 200 c-20-6-30-20-32-36 M{cx} 200 c20-6 30-20 32-36" fill="#BDEFC9"/>' +
  ''.join(f'<ellipse cx="{cx+dx}" cy="{y}" rx="11" ry="18" fill="#F4C27A" transform="rotate({r} {cx+dx} {y})"/>' for dx,y,r in [(0,60,0),(-15,88,-28),(15,88,28),(-15,118,-28),(15,118,28),(-15,148,-28),(15,148,28)]))
SACK = lambda cx: (f'<path d="M{cx-50} 116 C{cx-50} 96 {cx-40} 86 {cx-30} 82 L{cx-34} 66 H{cx+34} L{cx+30} 82 C{cx+40} 86 {cx+50} 96 {cx+50} 116 V222 c0 10 -8 14 -16 14 H{cx-34} c-8 0 -16 -4 -16 -14 Z" fill="#fff"/>'
  f'<path d="M{cx-30} 82 H{cx+30}"/>' + T(cx,170,'FARINE',24))
LOAF = lambda cx: (f'<g transform="rotate(-24 {cx} 150)"><path d="M{cx-92} 150 c0-26 168-34 186-12 c14 18-160 42-176 32 c-6-4-10-12-10-20 Z" fill="#F4C27A"/>'
  f'<path d="M{cx-44} 136 l18 14 M{cx} 130 l18 14 M{cx+44} 126 l18 14" stroke-width="5"/></g>')
def chain(w, labels=None, sub=None):
    h = 300 if labels else 250
    s = f'<svg width="{w}" viewBox="0 0 720 {h}" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
    s += WHEAT(100) + harrow(162,150) + SACK(340) + harrow(424,150) + LOAF(590)
    if labels:
        for cx, lab, col in zip((100,340,590), labels, ('#FFE0B8','#DCD3FF','#BDEFC9')):
            wd = 30 + 17*len(lab)
            s += f'<rect x="{cx-wd/2}" y="252" width="{wd}" height="44" rx="12" fill="{col}" stroke-width="5"/>' + T(cx,285,lab,30)
    return s + '</svg>'
SACK2 = ('<svg width="{w}" viewBox="0 0 260 250" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
  + SACK(110) + '<circle cx="196" cy="70" r="40" fill="#FF6B6B"/>' + T(196,84,'×2',40,'#fff') + '</svg>')
BREAD = ('<svg width="{w}" viewBox="0 0 400 230" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
  + LOAF(170).replace('rotate(-24','rotate(-14') + '<g transform="rotate(8 320 60)"><rect x="262" y="34" width="118" height="54" rx="12" fill="#fff"/>' + T(321,71,'1,20 €',28) + '</g></svg>')
OVEN = '''<svg width="{w}" viewBox="0 0 300 230" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<rect x="30" y="24" width="240" height="180" rx="20" fill="#FFB870"/><path d="M30 64 H270"/>
<circle cx="70" cy="44" r="8" fill="#fff"/><circle cx="100" cy="44" r="8" fill="#fff"/><rect x="190" y="36" width="56" height="16" rx="6" fill="#fff" stroke-width="5"/>
<rect x="58" y="84" width="184" height="96" rx="14" fill="#FFE0B8"/>
<path d="M90 166 c-8-16 6-24 4-40 c12 10 16 22 10 40 Z M140 166 c-10-20 8-30 4-50 c16 14 20 30 12 50 Z M190 166 c-8-16 6-24 4-40 c12 10 16 22 10 40 Z" fill="#FF6B6B" stroke-width="5"/>
<path d="M78 172 H222" stroke-width="5"/><path d="M50 204 V218 M250 204 V218"/></svg>'''
def bg2(a, b):
    return f'<div style="display:flex;justify-content:center;align-items:flex-end;gap:60px;transform:rotate(-3deg)">{a}{b}</div>'
TOWER = ('<svg width="{w}" viewBox="0 0 420 280" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
  '<rect x="60" y="214" width="130" height="50" rx="8" fill="#FFE0B8"/><rect x="60" y="150" width="130" height="64" rx="8" fill="#DCD3FF"/><rect x="60" y="20" width="130" height="130" rx="8" fill="#BDEFC9"/>'
  + T(125,248,'0,20 €',28) + T(125,192,'0,30 €',30) + T(125,95,'0,70 €',34)
  + '<path d="M222 24 h14 V260 h-14" stroke-width="5"/><g transform="rotate(-4 320 142)"><rect x="252" y="116" width="140" height="54" rx="12" fill="#FFD166"/>' + T(322,154,'1,20 €',34) + '</g></svg>')
SPLIT = ('<svg width="{w}" viewBox="0 0 720 170" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
  '<rect x="20" y="60" width="300" height="90" rx="10" fill="#BDEFC9"/><rect x="320" y="60" width="316" height="90" rx="10" fill="#DCD3FF"/><rect x="636" y="60" width="64" height="90" rx="10" fill="#FFD166"/>'
  + T(170,116,'salariés',30) + T(478,116,'entreprises',30) + T(668,116,'État',22)
  + '<path d="M20 36 V20 H700 V36" stroke-width="5"/><rect x="290" y="2" width="140" height="40" rx="10" fill="#fff" stroke-width="5"/>' + T(360,32,'1,20 €',26) + '</svg>')
COINS = ('<svg width="{w}" viewBox="0 0 600 150" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
  + ''.join(f'<circle cx="{x}" cy="75" r="62" fill="#FFD166"/><circle cx="{x}" cy="75" r="46" stroke-width="4"/>' + T(x,87,'1,20 €',30) for x in (80,300,520))
  + T(190,96,'=',56) + T(410,96,'=',56) + '</svg>')

# ---------- PARTIE 1 ----------
F = lambda n, t=6: foot('PARTIE 1', n, t)
P['p1'] = [
 cover(1, "C'est quoi, le PIB ?"),
 slide(f'''<div class="tag">Le PIB, en une phrase</div><div class="mid" style="gap:28px;margin:auto 0">
{bg2(CAR.format(w=300), PLATE.format(w=260))}
<p class="txt" style="font-size:38px">PIB = <b>Produit Intérieur Brut</b></p>
<p class="big" style="font-size:52px">La valeur de <span class="hl">tout ce qu'on produit</span><br>en France en 1 an</p>
{row('carton','Des biens','une voiture, une baguette…',OP)}
{row('menage','Des services','un resto, une coupe de cheveux…',GP)}
{result("→ environ 3 000 milliards d'€ en 2025")}</div>''', F(2)),
 slide(f'''<div class="tag">Seulement les produits finis</div><div class="mid" style="gap:34px;margin:auto 0">
{ill(chain(820, ['blé','farine','baguette']),0,-2)}
<p class="big" style="font-size:50px">On compte ce qui arrive<br><span class="hl">au bout de la chaîne</span></p>
{okrow('La baguette à 1,20 €',"c'est ce que tu achètes → on la compte",GP,'ok')}
{okrow('Le blé et la farine','ils servent à la fabriquer → on ne les compte pas',RP,'no')}</div>''', F(3)),
 slide(f'''<div class="tag">Pourquoi pas la farine ?</div><div class="mid" style="gap:40px;margin:auto 0">
{ill(SACK2.format(w=290),0,0)}
<p class="big" style="font-size:52px">Sinon, on la compterait<br><span class="hl">2 fois</span></p>
<div class="card" style="gap:12px;font-size:40px;font-weight:500;align-items:center;text-align:center">
<span>farine <b>0,50 €</b> + baguette <b>1,20 €</b></span><span>= <b style="text-decoration:line-through;text-decoration-color:#FF6B6B;text-decoration-thickness:6px">1,70 €</b></span></div>
{result("→ elle est déjà dans le prix de la baguette")}</div>''', F(4)),
 slide(f'''<div class="tag">Et le four du boulanger ?</div><div class="mid" style="gap:40px;margin:auto 0">
{ill(OVEN.format(w=330),0,0)}
<p class="big" style="font-size:54px">Lui, <span class="hl">on le compte</span></p>
{okrow('Il sert pendant des années','il ne disparaît pas dans la baguette',GP,'ok')}
{row('usine',"C'est un investissement",'comme une machine ou un camion',VP)}</div>''', F(5)),
 slide(f'''<div class="tag">À retenir</div><div class="mid" style="gap:44px;margin:auto 0">
{ill(BREAD.format(w=480),0,0)}
<p class="big" style="font-size:54px">Le PIB, c'est la valeur<br>de <span class="hl">ce qu'on produit en 1 an</span></p>
<p class="txt" style="font-size:40px;line-height:1.45">On compte les <b>produits finis</b> et les <b>investissements</b>.<br>Pas ce qui sert à les fabriquer.</p>
{nextpost(2,'3 façons de le calculer')}</div>''', F(6)),
]

# ---------- PARTIE 2 ----------
F = lambda n, t=6: foot('PARTIE 2', n, t)
P['p2'] = [
 cover(2, '3 façons de le calculer'),
 slide(f'''<div class="tag">Suivons une baguette</div><div class="mid" style="gap:30px;margin:auto 0">
{ill(chain(820, ['0,20 €','0,50 €','1,20 €']),0,-2)}
{row('menage',"L'agriculteur",'vend son blé 0,20 € au meunier',OP)}
{row('usine','Le meunier','vend sa farine 0,50 € au boulanger',VP)}
{row('carton','Le boulanger','vend sa baguette 1,20 € à Emma',GP)}</div>''', F(2)),
 slide(f'''<div class="tag">1. Ce qu'on produit</div><div class="mid" style="gap:50px;margin:auto 0">
{ill(BREAD.format(w=520),0,0)}
<p class="big" style="font-size:54px">On regarde<br><span class="hl">le produit fini</span></p>
{row('euro','La baguette achetée par Emma','1,20 €',Y)}
{result('→ PIB = 1,20 €')}</div>''', F(3)),
 slide(f'''<div class="tag">2. Ce que chacun ajoute</div><div class="mid" style="gap:26px;margin:auto 0">
{ill(TOWER.format(w=440),0,0)}
<p class="txt" style="font-size:38px">Valeur ajoutée = <b>ce que tu vends</b> − <b>ce que tu as acheté</b></p>
{row('menage',"L'agriculteur : 0,20 €",'0,20 − 0',OP)}
{row('usine','Le meunier : 0,30 €','0,50 − 0,20',VP)}
{row('carton','Le boulanger : 0,70 €','1,20 − 0,50',GP)}</div>''', F(4)),
 slide(f'''<div class="tag">3. Ce que chacun gagne</div><div class="mid" style="gap:30px;margin:auto 0">
{ill(SPLIT.format(w=720),0,-2)}
<p class="big" style="font-size:52px">Les 1,20 € sont <span class="hl">partagés</span></p>
{row('menage','Les salariés : 0,55 €','leurs salaires',GP)}
{row('usine','Les entreprises : 0,57 €','ce qu\'il leur reste',VP)}
{row('etat',"L'État : 0,08 €",'les taxes',Y)}</div>''', F(5)),
 slide(f'''<div class="tag">À retenir</div><div class="mid" style="gap:24px;margin:auto 0">
{ill(COINS.format(w=540),0,-2)}
<p class="big" style="font-size:50px">3 façons de calculer,<br><span class="hl">le même résultat</span></p>
{row('carton',"Ce qu'on produit",'le produit fini',OP)}
{row('up','Ce que chacun ajoute','la valeur ajoutée',VP)}
{row('euro','Ce que chacun gagne','salaires, entreprises, État',GP)}
{nextpost('B','PIB réel et PIB nominal').replace(f'Partie B/{NPARTS}','Bonus')}</div>''', F(6)),
]

# ---------- BONUS ----------
def pile(x, n, price, year, col):
    s = ''.join(f'<g transform="translate({x} {150-i*26}) rotate(-6)"><path d="M0 0 c0-14 130-18 140-6 c8 10-124 22-134 16 c-4-2-6-6-6-10 Z" fill="#F4C27A"/></g>' for i in range(n))
    return s + f'<rect x="{x-6}" y="196" width="156" height="48" rx="12" fill="{col}" stroke-width="5"/>' + T(x+72,229,year,28) + f'<g transform="rotate(6 {x+110} 40)"><rect x="{x+56}" y="14" width="112" height="50" rx="12" fill="#fff" stroke-width="5"/>' + T(x+112,49,price,28) + '</g>'
PILES = ('<svg width="{w}" viewBox="0 0 520 260" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
  + pile(30,4,'1,00 €','2024','#DCD3FF') + pile(330,4,'1,10 €','2025','#FFE0B8') + harrow(222,130) + '</svg>')
def bar(x, h, col, lab, val):
    return f'<rect x="{x}" y="{230-h}" width="120" height="{h}" rx="10" fill="{col}"/>' + T(x+60,222-h,val,32) + T(x+60,272,lab,28)
BARS = ('<svg width="{w}" viewBox="0 0 520 290" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
  + bar(30,171,'#FFE0B8','nominal','+1,9 %') + bar(200,99,'#FF9E9E','prix','+1,1 %') + bar(370,72,'#BDEFC9','réel','+0,8 %')
  + '<path d="M10 230 H510"/></svg>')
TAGS = ('<svg width="{w}" viewBox="0 0 520 170" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
  '<g transform="rotate(-6 120 85)"><path d="M20 85 L56 45 H220 V125 H56 Z" fill="#FFE0B8"/><circle cx="52" cy="85" r="8" fill="#fff"/>' + T(140,98,'110 €',38) + '<path d="M80 92 H200" stroke="#FF6B6B" stroke-width="8"/></g>'
  + harrow(236,85) + '<g transform="rotate(4 400 85)"><path d="M300 85 L336 45 H500 V125 H336 Z" fill="#BDEFC9"/><circle cx="332" cy="85" r="8" fill="#fff"/>' + T(420,98,'100 €',38) + '</g>'
  + T(260,160,'sans la hausse des prix',24) + '</svg>')
LOUPE = ('<svg width="{w}" viewBox="0 0 360 220" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
  + LOAF(150).replace('rotate(-24','rotate(-10') + '<circle cx="250" cy="90" r="62" fill="#fff" fill-opacity=".55"/><path d="M294 134 L340 190" stroke-width="16"/>' + T(250,102,'réel',34) + '</svg>')
F = lambda n, t=5: foot('', n, t, bonus=True)
P['bonus'] = [
 cover(0, 'PIB réel et PIB nominal', dark=True),
 slide(f'''<div class="tag">Le piège des prix</div><div class="mid" style="gap:30px;margin:auto 0">
{ill(PILES.format(w=720),0,-2)}
{row('carton','Le boulanger vend 100 baguettes','en 2024 et en 2025, pareil',VP)}
{upr('Mais le prix passe de 1 € à 1,10 €','100 € → 110 € de baguettes vendues',OP)}
{result("→ +10 %… sans 1 baguette de plus")}</div>''', F(2)),
 slide(f'''<div class="tag">Nominal ou réel ?</div><div class="mid" style="gap:36px;margin:auto 0">
{ill(TAGS.format(w=620),0,0)}
<div class="card" style="background:{OP};gap:10px"><b style="font-size:46px">PIB nominal : +10 %</b><span style="font-size:34px;font-weight:500">calculé avec les prix de l'année → il grossit avec les prix</span></div>
<div class="card" style="background:{GP};gap:10px"><b style="font-size:46px">PIB réel : 0 %</b><span style="font-size:34px;font-weight:500">on enlève la hausse des prix → il montre ce qu'on produit vraiment</span></div>
{result("→ le réel : ce qu'on produit vraiment")}</div>''', F(3)),
 slide(f'''<div class="tag">La France en 2025</div><div class="mid" style="gap:40px;margin:auto 0">
{ill(BARS.format(w=700),0,0)}
<p class="big" style="font-size:50px">Sur les +1,9 %, <span class="hl">+1,1 % viennent des prix</span></p>
{result("→ la vraie croissance : +0,8 %")}</div>''', F(4)),
 slide(f'''<div class="tag">À retenir</div><div class="mid" style="gap:40px;margin:auto 0">
{ill(LOUPE.format(w=420),0,0)}
<p class="big" style="font-size:54px">Quand on parle de <span class="hl">croissance</span>,<br>c'est le PIB réel</p>
{row('euro','PIB nominal','avec la hausse des prix',OP)}
{row('carton','PIB réel','ce qu\'on produit vraiment',GP)}
{quizblock}</div>''', F(5)),
]
