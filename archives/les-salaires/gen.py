import os, sys, json
TH = sys.argv[1] if len(sys.argv) > 1 else '#C9F2DF'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'slides'
os.makedirs(OUT, exist_ok=True)
THEME='LES SALAIRES'
NPARTS=2
K = '#121212'; Y = '#FFD166'; GP = '#BDEFC9'; RP = '#FFC9C9'; VP = '#DCD3FF'; BP = '#CDE6FF'; OP = '#FFE0B8'

CSS = f"""@font-face{{font-family:F;src:url(../Fredoka.ttf);font-weight:300 700}}
html,body{{margin:0}}
.s{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:F;color:{K};box-sizing:border-box}}
.in{{position:relative;height:100%;box-sizing:border-box;display:flex;flex-direction:column;gap:40px;padding:80px 72px 170px}}
.tag{{align-self:flex-start;background:#fff;border-radius:28px;padding:10px 34px 16px;transform:rotate(-2deg);box-shadow:0 10px 0 {K};font-weight:700;font-size:58px;line-height:1;white-space:nowrap}}
.mid{{display:flex;flex-direction:column;gap:46px;margin:auto 0}}
.big{{margin:0;text-align:center;font-weight:600;font-size:66px;line-height:1.2}}
.txt{{margin:0;text-align:center;font-weight:500;font-size:46px;line-height:1.3}}
.hl{{background:{Y};border-radius:12px;padding:0 12px 6px;-webkit-box-decoration-break:clone;box-decoration-break:clone}}
.card{{background:#fff;border-radius:36px;box-shadow:0 12px 0 {K};padding:36px 36px 40px;display:flex;flex-direction:column;gap:22px}}
.row{{border-radius:28px;box-shadow:0 9px 0 {K};padding:20px 26px;display:flex;align-items:center;gap:24px}}
.ic{{flex:none;width:92px;height:92px;border-radius:50%;background:#fff;border:5px solid {K};display:flex;align-items:center;justify-content:center;box-sizing:border-box}}
.rt{{display:flex;flex-direction:column;gap:4px;flex:1}}
.rt b{{font-weight:700;font-size:42px;line-height:1.1}}
.rt span{{font-weight:400;font-size:32px;line-height:1.25}}
.rt .ex{{display:block;margin-top:4px;font-weight:600;font-size:30px;font-style:normal}}
.arrow{{text-align:center;font-weight:700;font-size:56px;line-height:.8}}
.foot{{position:absolute;left:72px;right:72px;bottom:56px;display:flex;justify-content:space-between;align-items:center}}
.pill{{display:flex;align-items:center;gap:14px;background:{K};border-radius:999px;padding:10px 26px 14px;transform:rotate(-2deg);font-weight:700;font-size:32px;line-height:1;color:#fff}}
"""

ICON = {
 'menage': '<circle cx="32" cy="20" r="10"/><path d="M14 54 C14 40 22 33 32 33 C42 33 50 40 50 54 Z"/>',
 'usine': '<path d="M8 54 V30 L22 38 V30 L36 38 V14 H48 V54 Z"/><path d="M8 54 H56"/>',
 'etat': '<path d="M8 24 L32 10 L56 24 Z"/><path d="M14 28 V48 M26 28 V48 M38 28 V48 M50 28 V48"/><path d="M8 54 H56"/>',
 'monde': '<circle cx="32" cy="32" r="22"/><path d="M10 32 H54"/><path d="M32 10 C22 22 22 42 32 54 C42 42 42 22 32 10"/>',
 'carton': '<path d="M10 22 L32 12 L54 22 V46 L32 56 L10 46 Z"/><path d="M10 22 L32 32 L54 22 M32 32 V56"/>',
 'up': '<path d="M32 52 V14 M18 28 L32 14 L46 28"/>',
 'down': '<path d="M32 12 V50 M18 36 L32 50 L46 36"/>',
 'euro': '<path d="M46 16 C40 11 32 10 26 14 C18 19 16 30 18 38 C20 48 32 56 46 48"/><path d="M10 28 H36 M10 38 H34"/>',
 'pourcent': '<circle cx="20" cy="20" r="7"/><circle cx="44" cy="44" r="7"/><path d="M48 14 L16 50"/>',
 'cle': '<circle cx="22" cy="32" r="12"/><path d="M34 32 H56 M48 32 V42 M56 32 V40"/>',
 'piege': '<path d="M32 10 L56 52 H8 Z"/><path d="M32 26 V38"/><circle cx="32" cy="45" r="1.5"/>',
 'pont': '<path d="M6 40 H58"/><path d="M10 40 C18 22 46 22 54 40"/><path d="M18 40 V52 M46 40 V52 M32 26 V40"/>',
 'cadenas': '<rect x="14" y="28" width="36" height="26" rx="5"/><path d="M22 28 V20 a10 10 0 0 1 20 0 V28"/>',
}
def ic(name, color=K, size=56):
    return f'<div class="ic"><svg width="{size}" height="{size}" viewBox="0 0 64 64" fill="none" stroke="{color}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">{ICON[name]}</svg></div>'

def row(icon, title, sub, bg):
    return f'<div class="row" style="background:{bg}">{ic(icon)}<div class="rt"><b>{title}</b><span>{sub}</span></div></div>'

LOGO_S = '<img src="../logo.png" style="width:150px;transform:rotate(-4deg)">'
def foot(label, n, tot, bonus=False):
    lab = f'<span style="color:{Y}">BONUS</span>' if bonus else f'<span style="color:{Y}">{label}</span>'
    return f'<div class="foot">{LOGO_S}<div class="pill">{lab}<span>{n}/{tot}</span></div></div>'

SWIPE = '<div style="position:absolute;right:72px;bottom:56px"><svg width="150" height="118" viewBox="0 0 100 78" fill="none" stroke="#121212" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M84 16 C68 4 44 4 26 14"/><path d="M33 5 L26 14 L36 19"/><g transform="translate(34 14)"><path fill="#fff" d="M28 42 V12 a4 4 0 0 1 8 0 V30 V26 a4 4 0 0 1 8 0 V32 V29 a4 4 0 0 1 8 0 V44 C52 54 46 60 38 60 H34 C28 60 24 57 21 52 L13 40 a4 4 0 0 1 6.5 -4.5 L28 42 Z"/></g></svg></div>'

def cover(part, sub, dark=False):
    bg = K if dark else TH
    shadow = '#fff' if dark else K
    card_bg = TH if dark else '#fff'
    if dark:
        sticker = f'<div style="position:absolute;right:70px;top:-150px;background:{Y};border:5px solid {K};border-radius:30px;padding:12px 40px 20px;transform:rotate(8deg);box-shadow:7px 11px 0 {K};font-weight:700;font-size:96px;line-height:1">BONUS</div>'
    else:
        sticker = ''
    partpill = '' if (dark and not part) else f'<div style="background:{Y};color:{K};border:5px solid {K};border-radius:999px;padding:14px 50px 22px;transform:rotate(2deg);box-shadow:7px 11px 0 {K};font-weight:700;font-size:60px;line-height:1;white-space:nowrap">Partie {part}/{NPARTS}</div>'
    subpill = f'<div style="background:#FF6B6B;color:#fff;border:5px solid {K};border-radius:32px;padding:16px 40px 24px;transform:rotate({2 if dark else -1.5}deg);box-shadow:7px 11px 0 {shadow if dark else K};font-weight:{600 if dark else 700};font-size:{70 if dark else (84 if len(sub)<16 else 66)}px;line-height:1.1;white-space:nowrap">{sub}</div>'
    swipe = SWIPE.replace('stroke="#121212" stroke-width="4"', f'stroke="{"#fff" if dark else K}" stroke-width="4"').replace('fill="#fff"', f'fill="{K if dark else "#fff"}"')
    return f'''<div class="s" style="background:{bg}"><div class="in" style="justify-content:space-between;gap:0">
<img src="../logo.png" style="width:240px;transform:rotate(-4deg);align-self:flex-start">
<div style="display:flex;flex-direction:column;gap:{48 if not dark else 64}px;align-items:center">
<div style="position:relative"><div style="background:{card_bg};border:6px solid {K};border-radius:44px;padding:26px 0 40px;width:860px;box-sizing:border-box;transform:rotate(-2deg);box-shadow:10px 18px 0 {shadow};font-weight:700;line-height:1.05;text-align:center;white-space:nowrap"><span class="fit" style="font-size:124px;display:inline-block">{THEME}</span></div>{sticker}</div>
{partpill}{subpill}</div><div></div></div>{swipe}</div>'''

def nextpost(n, t):
    return f'<div style="background:{K};color:#fff;border-radius:30px;padding:16px 30px 20px;display:flex;align-items:center;justify-content:space-between;gap:20px;transform:rotate(-1deg)"><div style="display:flex;flex-direction:column;gap:6px"><span style="color:{Y};font-weight:700;font-size:30px">Prochain post · Partie {n}/{NPARTS}</span><span style="font-weight:600;font-size:42px;line-height:1.1">{t}</span></div><span style="font-weight:700;font-size:64px;color:{Y}">→</span></div>'

def slide(inner, footer, bg=None):
    return f'<div class="s" style="background:{bg or TH}"><div class="in">{inner}</div>{footer}</div>'

def tile(icon,who,verb,ex,bg,rot):
    return f'<div style="background:{bg};border-radius:34px;box-shadow:0 10px 0 {K};padding:30px 24px 30px;display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px;transform:rotate({rot}deg)">{ic(icon,K,64).replace("width:92px;height:92px","width:116px;height:116px")}<b style="font-size:40px;line-height:1.1">{who}</b><span style="font-weight:600;font-size:32px;background:#fff;border-radius:999px;padding:4px 18px 8px">{verb}</span><span style="font-size:28px">{ex}</span></div>'
def why(who,what,ex,bg):
    return f'<div style="display:flex;align-items:stretch;border-radius:30px;box-shadow:0 10px 0 {K};overflow:hidden;background:#fff"><div style="background:{bg};width:290px;flex:none;display:flex;align-items:center;justify-content:center;padding:20px;border-right:4px solid {K}"><b style="font-size:38px;text-align:center;line-height:1.1">{who}</b></div><div style="padding:38px 28px;display:flex;flex-direction:column;gap:10px;justify-content:center"><b style="font-size:40px;line-height:1.15">→ {what}</b><span style="font-size:32px;font-weight:500">{ex}</span></div></div>'

PIG = """<svg width="{w}" viewBox="0 0 220 190" fill="none" stroke="#121212" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
<g transform="translate(0 6)">{coin}
<path d="M44 152 v20 h20 v-14 M136 156 v16 h20 v-20" fill="#FF9EB5"/>
<ellipse cx="104" cy="112" rx="76" ry="56" fill="#FFB3C6"/>
<path d="M62 64 L56 36 L86 56" fill="#FF9EB5"/>
<rect x="166" y="96" width="34" height="34" rx="12" fill="#FF9EB5"/>
<circle cx="178" cy="113" r="3" fill="#121212" stroke="none"/><circle cx="189" cy="113" r="3" fill="#121212" stroke="none"/>
<circle cx="146" cy="96" r="5" fill="#121212" stroke="none"/>
<path d="M86 66 h40"/>
<path d="M28 108 c-14 -4 -14 -20 0 -16"/>
{extra}</g></svg>"""
def pig(w=260, coin=True, sad=False):
    c = '<g transform="translate(92 -4)"><ellipse cx="14" cy="22" rx="20" ry="20" fill="#FFD166"/><path d="M14 12 v20"/></g>' if coin else ''
    e = '<path d="M128 126 q10 -10 22 0" />' if sad else '<path d="M130 122 q10 10 22 0"/>'
    if sad: e += '<path d="M60 92 l14 22 l-10 6 l16 22" stroke="#121212" stroke-width="5"/>'
    return PIG.format(w=w, coin=c, extra=e)

def deco(svg, right=80, bottom=150, rot=-8):
    return f'<div style="position:absolute;right:{right}px;bottom:{bottom}px;transform:rotate({rot}deg);pointer-events:none">{svg}</div>'

def jar(w=230, full=True):
    coins_full = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="22" ry="9" fill="#FFD166"/>' for x,y in [(70,196),(112,196),(150,196),(88,184),(132,184),(70,172),(112,172),(150,172),(90,160),(130,160),(110,148)])
    coins_few = '<ellipse cx="96" cy="196" rx="22" ry="9" fill="#FFD166"/><ellipse cx="136" cy="198" rx="22" ry="9" fill="#FFD166"/>'
    falling = '<g transform="translate(160 18) rotate(20)"><ellipse cx="0" cy="0" rx="20" ry="20" fill="#FFD166"/><path d="M0 -9 v18"/></g>' if full else '<path d="M188 70 q8 12 0 18 q-8 -6 0 -18 Z" fill="#9AD4FF" stroke-width="4"/>'
    return f"""<svg width="{w}" viewBox="0 0 220 230" fill="none" stroke="#121212" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
{falling}
<rect x="62" y="46" width="96" height="24" rx="8" fill="#B9A7FF"/>
<path d="M58 70 h104 c18 0 26 14 26 30 v96 c0 14 -10 24 -24 24 h-108 c-14 0 -24 -10 -24 -24 v-96 c0 -16 8 -30 26 -30 Z" fill="#EAF6FF"/>
{coins_full if full else coins_few}
<rect x="52" y="104" width="116" height="34" rx="8" fill="#fff" stroke-width="5"/>
<text x="110" y="129" text-anchor="middle" font-family="F" font-weight="700" font-size="22" fill="#121212" stroke="none">ÉPARGNE</text>
<path d="M50 160 v28" stroke="#fff" stroke-width="7" opacity=".9"/>
</svg>"""

P = {}
RP = '#FFFFFF'  # fond corail : blocs rouges en blanc pour qu'ils ressortent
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

# ---------- PARTIE 1 ----------
F = lambda n, t=7: foot('PARTIE 1', n, t)
P['p1'] = [
 cover(1, 'Comment se fixe ton salaire ?'),
 slide(f'''<div class="tag">Ton salaire, c'est une négociation</div><div class="mid" style="gap:44px;margin:auto 0">
{ill(HAND.format(w=520),0,0)}
{row('menage','D\'un côté : toi','seul, ou avec un syndicat',BP)}
{row('usine','De l\'autre : l\'employeur','il veut payer le moins possible',VP)}
{result('→ le salaire, c\'est le point d\'accord')}</div>''', F(2)),
 slide(f'''<div class="tag">Facile à remplacer ?</div><div class="mid" style="gap:30px;margin:auto 0">
{ill(CROWD.format(w=640),0,0)}
<p class="big" style="font-size:48px">Ton salaire dépend de<br><span class="hl">qui d\'autre</span> peut faire ton travail</p>
<div class="card" style="background:{OP};gap:8px"><b style="font-size:44px">Facile à remplacer</b><span style="font-size:36px;font-weight:500">50 candidats pour le même poste</span><i class="ex" style="font-size:32px">ex. : serveur, livreur</i><b style="font-size:38px">→ salaire plus bas</b></div>
<div class="card" style="background:{GP};gap:8px"><b style="font-size:44px">Difficile à remplacer</b><span style="font-size:36px;font-weight:500">presque personne d\'autre ne sait le faire</span><i class="ex" style="font-size:32px">ex. : chirurgien, développeur expert</i><b style="font-size:38px">→ salaire plus haut</b></div></div>''', F(3)),
 slide(f'''<div class="tag">Le lien du salaire avec le chômage</div><div class="mid" style="gap:34px;margin:auto 0">
{ill(GRID.format(w=600),0,0)}
<p class="big" style="font-size:50px">Sur <span class="hl">100 personnes</span><br>qui veulent travailler…</p>
<div style="display:flex;gap:30px"><div class="card" style="flex:1;background:{BP};align-items:center;text-align:center;gap:8px"><b style="font-size:84px">92</b><span style="font-size:34px;font-weight:500">ont un emploi</span></div>
<div class="card" style="flex:1;background:{Y};align-items:center;text-align:center;gap:8px"><b style="font-size:84px">8</b><span style="font-size:34px;font-weight:500">en cherchent un</span></div></div>
{result('→ le taux de chômage est de 8 %')}
<p class="txt" style="font-size:36px">En France fin 2026 : <b>8,2 %</b> (Insee).<br>Étudiants et retraités ne comptent pas.</p></div>''', F(4)),
 slide(f'''<div class="tag">Le chômage change tout</div><div class="mid" style="gap:34px;margin:auto 0">
{ill(SCALE.format(w=420),0,0)}
<div class="card" style="background:{GP};gap:10px"><b style="font-size:46px">Chômage bas</b><span style="font-size:36px;font-weight:500">les entreprises ont du mal à recruter</span><b style="font-size:38px">→ tu peux demander un salaire plus haut</b></div>
<div class="card" style="background:{OP};gap:10px"><b style="font-size:46px">Chômage haut</b><span style="font-size:36px;font-weight:500">beaucoup de candidats, peur de perdre son job</span><b style="font-size:38px">→ les salaires montent peu</b></div>
<p class="txt" style="font-size:40px">Plus il y a de chômage,<br><b>moins le salarié a de pouvoir.</b></p></div>''', F(5)),
 slide(f'''<div class="tag">Le salaire minimum que tu acceptes</div><div class="mid" style="gap:40px;margin:auto 0">
{ill(SLIP.format(w=280),0,0)}
{row('menage','Emma refuse tout job sous 1 800 €','c\'est son « salaire de réserve »',VP)}
{row('euro','Il monte si…','les allocations chômage sont plus hautes<i class="ex">ou si le travail est pénible, loin de chez elle…</i>',BP)}</div>''', F(6)),
 slide(f'''<div class="tag">Payer plus… exprès !</div><div class="mid" style="gap:20px;margin:auto 0">
<p class="big" style="font-size:52px">Certaines entreprises paient<br><span class="hl">plus que nécessaire</span></p>
{ill(MONEYUP.format(w=200),0,0)}
{row('coeur','Pour motiver','un salarié bien payé travaille mieux',OP)}
{row('cadenas','Pour garder','moins de départs, moins de recrutements',VP)}
{row('up','Pour gagner plus','des salariés plus efficaces = entreprise plus performante',BP)}
{nextpost(2,'Salaires et prix')}</div>''', F(7)),
]


BAGUETTE = '''<svg width="{w}" viewBox="0 0 360 150" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<g transform="rotate(-10 150 80)"><path d="M30 90 C30 60 260 40 280 60 C300 80 70 120 40 112 C32 110 30 100 30 90 Z" fill="#F4C27A"/><path d="M90 76 L110 92 M140 68 L160 84 M190 62 L210 78" stroke-width="5"/></g>
<g transform="rotate(8 300 50)"><rect x="252" y="20" width="96" height="48" rx="10" fill="#fff"/><text x="300" y="53" text-anchor="middle" font-family="F" font-weight="700" font-size="24" fill="#121212" stroke="none">1,25 €</text></g></svg>'''
CART = '''<svg width="{w}" viewBox="0 0 300 170" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<path d="M10 20 H40 L66 120 H220 L246 50 H54" fill="#fff"/><rect x="80" y="30" width="34" height="34" rx="6" fill="#FF9E9E"/><rect x="122" y="22" width="30" height="42" rx="6" fill="#7FDDB5"/><circle cx="182" cy="44" r="18" fill="#FFD166"/>
<circle cx="90" cy="146" r="14" fill="#fff"/><circle cx="196" cy="146" r="14" fill="#fff"/><path d="M262 120 V40 M244 58 L262 40 L280 58" stroke="#FF6B6B" stroke-width="10"/></svg>'''
MARGIN = '''<svg width="{w}" viewBox="0 0 420 160" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<rect x="30" y="100" width="120" height="50" rx="8" fill="#CDE6FF"/><rect x="30" y="20" width="120" height="80" rx="8" fill="#FF9E9E"/>
<text x="90" y="66" text-anchor="middle" font-family="F" font-weight="700" font-size="20" fill="#121212" stroke="none">marge</text><text x="90" y="132" text-anchor="middle" font-family="F" font-weight="700" font-size="20" fill="#121212" stroke="none">coûts</text>
<rect x="270" y="100" width="120" height="50" rx="8" fill="#CDE6FF"/><rect x="270" y="76" width="120" height="24" rx="6" fill="#7FDDB5"/>
<text x="330" y="132" text-anchor="middle" font-family="F" font-weight="700" font-size="20" fill="#121212" stroke="none">coûts</text><text x="330" y="66" text-anchor="middle" font-family="F" font-weight="700" font-size="18" fill="#121212" stroke="none">petite marge</text>
<text x="210" y="100" text-anchor="middle" font-family="F" font-weight="700" font-size="26" fill="#121212" stroke="none">vs</text></svg>'''

# ---------- PARTIE 2 ----------
F = lambda n, t=7: foot('PARTIE 2', n, t)
P['p2'] = [
 cover(2, 'Salaires et prix'),
 slide(f'''<div class="tag">Comment on fixe un prix</div><div class="mid" style="gap:30px;margin:auto 0">
{ill(PRICE.format(w=280),0,0)}
{row('usine','Ses coûts','salaires, matières premières, machines',BP)}
<div class="arrow">+</div>
{row('euro','Sa marge','ce qu\'elle garde pour elle',OP)}
{result('→ ça donne le prix de vente')}</div>''', F(2)),
 slide(f'''<div class="tag">Salaires ↑ = prix ↑</div><div class="mid" style="gap:22px;margin:auto 0">
{ill(BAGUETTE.format(w=360),0,0)}
{upr('Le boulanger augmente ses salariés','',GP).replace('#FF6B6B','#7FDDB5')}<div class="arrow">↓</div>
{upr('Ses coûts augmentent','',VP).replace('#FF6B6B','#7FDDB5')}<div class="arrow">↓</div>
{upr('Il monte le prix de la baguette','ex. : de 1,20 € à 1,25 €',OP).replace('#FF6B6B','#7FDDB5')}
{result('→ les salaires se retrouvent dans les prix')}</div>''', F(3)),
 slide(f'''<div class="tag">Ton salaire réel</div><div class="mid" style="gap:32px;margin:auto 0">
{ill(CART.format(w=300),0,0)}
<p class="big" style="font-size:52px">Ce qui compte, c'est<br><span class="hl">ce que ton salaire achète</span></p>
{upr('Le salaire d\'Emma : +3 %','2 000 € → 2 060 €',GP).replace('#FF6B6B','#7FDDB5')}
{upr('Les prix : +5 %','son caddie passe de 100 € à 105 €',OP)}
{result('→ elle gagne plus… mais peut acheter moins',RP)}</div>''', F(4)),
 slide(f'''<div class="tag">Et les marges ?</div><div class="mid" style="gap:32px;margin:auto 0">
{ill(MARGIN.format(w=520),0,0)}
<div class="card" style="background:{VP};gap:10px"><b style="font-size:46px">Grosses marges</b><span style="font-size:36px;font-weight:500">les prix sont plus hauts</span><b style="font-size:38px">→ ton salaire achète moins</b></div>
<div class="card" style="background:{GP};gap:10px"><b style="font-size:46px">Petites marges</b><span style="font-size:36px;font-weight:500">beaucoup de concurrence, prix plus bas</span><b style="font-size:38px">→ ton salaire achète plus</b></div>
<p class="txt" style="font-size:38px">La concurrence protège<br><b>ton pouvoir d'achat.</b></p></div>''', F(5)),
 slide(f'''<div class="tag">La spirale salaires-prix</div><div class="mid" style="gap:36px;margin:auto 0">
{ill(SPIRAL.format(w=380),0,0)}
<p class="txt" style="font-size:40px">Les prix montent → les salariés<br>demandent plus → <b>les prix remontent</b>…</p>
{result('→ c\'est comme ça que l\'inflation peut s\'emballer')}</div>''', F(6)),
 slide(f'''<div class="tag">À retenir</div><div class="mid" style="gap:44px;margin:auto 0">
{ill(SLIP.format(w=240),0,0)}
<p class="big" style="font-size:52px">Ton salaire dépend<br><span class="hl">du chômage et des prix</span></p>
<p class="txt" style="font-size:38px">Peu de chômage → tu peux demander plus.<br>Prix qui montent → ton salaire <b>achète moins</b>.</p>
{nextpost('B','Le SMIC, le salaire minimum').replace(f'Partie B/{NPARTS}','Bonus')}</div>''', F(7)),
]


WAVE = '''<svg width="{w}" viewBox="0 0 440 190" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<path d="M20 20 V170 H425"/><path d="M30 100 H420" stroke-dasharray="12 10" stroke-width="4"/>
<path d="M34 100 C70 40 110 40 140 100 S210 160 240 100 S310 40 340 100 S400 150 416 110" stroke="#FF6B6B" stroke-width="9"/>
<text x="360" y="92" font-family="F" font-weight="700" font-size="18" fill="#121212" stroke="none">normal</text>
<text x="90" y="32" text-anchor="middle" font-family="F" font-weight="700" font-size="17" fill="#121212" stroke="none">crise</text>
<text x="190" y="186" text-anchor="middle" font-family="F" font-weight="700" font-size="17" fill="#121212" stroke="none">ça va bien</text></svg>'''
GAUGE = '''<svg width="{w}" viewBox="0 0 260 160" fill="none" stroke="#121212" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
<path d="M30 140 A100 100 0 0 1 230 140" fill="#fff"/><path d="M30 140 A100 100 0 0 1 80 54" stroke="#7FDDB5" stroke-width="16"/><path d="M80 54 A100 100 0 0 1 180 54" stroke="#FFD166" stroke-width="16"/><path d="M180 54 A100 100 0 0 1 230 140" stroke="#FF6B6B" stroke-width="16"/>
<path d="M130 140 L190 74" stroke-width="8"/><circle cx="130" cy="140" r="12" fill="#121212"/></svg>'''

# ---------- BONUS ----------
SMICIMG = '''<svg width="{w}" viewBox="0 0 320 190" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<rect x="40" y="70" width="56" height="80" rx="8" fill="#CDE6FF"/><rect x="132" y="30" width="56" height="120" rx="8" fill="#7FDDB5"/><rect x="224" y="96" width="56" height="54" rx="8" fill="#FFD166"/>
<rect x="14" y="150" width="292" height="34" rx="8" fill="#FF6B6B"/>
<text x="160" y="175" text-anchor="middle" font-family="F" font-weight="700" font-size="22" fill="#fff" stroke="none">SMIC : le plancher</text></svg>'''
CAL = '''<svg width="{w}" viewBox="0 0 300 160" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<rect x="20" y="24" width="120" height="116" rx="12" fill="#fff"/><path d="M20 54 H140" stroke-width="8"/><path d="M46 12 V34 M114 12 V34"/>
<text x="80" y="104" text-anchor="middle" font-family="F" font-weight="700" font-size="30" fill="#121212" stroke="none">1er jan.</text>
<path d="M170 140 L200 100 L230 110 L270 50" stroke="#FF6B6B" stroke-width="9"/><path d="M246 50 L270 48 L268 72" stroke="#FF6B6B" stroke-width="9"/>
<text x="230" y="156" text-anchor="middle" font-family="F" font-weight="700" font-size="18" fill="#121212" stroke="none">prix +2 %</text></svg>'''
F = lambda n, t=5: foot('', n, t, bonus=True)
P['bonus'] = [
 cover(0, 'Le SMIC,<br>le salaire minimum', dark=True).replace('white-space:nowrap">Le SMIC','white-space:normal;text-align:center">Le SMIC'),
 slide(f'''<div class="tag">C'est quoi, le SMIC ?</div><div class="mid" style="gap:40px;margin:auto 0">
{ill(SMICIMG.format(w=480),0,0)}
<p class="big" style="font-size:50px">Le salaire <span class="hl">le plus bas autorisé</span><br>en France</p>
{row('euro','Environ 1 478 € net par mois','pour un temps plein (35 h), depuis juin 2026',Y)}
{row('etat','Fixé par l\'État','il s\'applique à toutes les entreprises',VP)}</div>''', F(2)),
 slide(f'''<div class="tag">Comment il augmente ?</div><div class="mid" style="gap:34px;margin:auto 0">
{ill(CAL.format(w=440),0,0)}
{upr('Chaque 1er janvier','il est revu automatiquement',BP).replace('#FF6B6B','#7FDDB5')}
{upr('Et dès que les prix montent de 2 %','ex. : +2,41 % en juin 2026',OP).replace('#FF6B6B','#7FDDB5')}
{result('→ il suit les prix, pour protéger ton pouvoir d\'achat')}</div>''', F(3)),
 slide(f'''<div class="tag">Pourquoi on en débat ?</div><div class="mid" style="gap:40px;margin:auto 0">
{ill(SCALE.format(w=400),0,0)}
<div class="card" style="background:{GP};gap:10px"><b style="font-size:44px">Ceux qui veulent l'augmenter</b><span style="font-size:36px;font-weight:500">il protège les salariés les moins payés</span></div>
<div class="card" style="background:{OP};gap:10px"><b style="font-size:44px">Ceux qui s'en méfient</b><span style="font-size:36px;font-weight:500">trop haut, des entreprises embaucheraient moins</span></div></div>''', F(4)),
 slide(f'''<div class="tag">À retenir</div><div class="mid" style="gap:44px;margin:auto 0">
{ill(SLIP.format(w=240),0,0)}
<p class="big" style="font-size:52px">Le SMIC, c'est<br><span class="hl">le plancher</span> des salaires</p>
<p class="txt" style="font-size:38px">Au-dessus, ton salaire se <b>négocie</b>.<br>En dessous, c'est <b>interdit</b>.</p>
{quizblock}</div>''', F(5)),
]
FITJS = "<script>/*fitjs*/document.fonts.ready.then(()=>{for(const e of document.querySelectorAll('.fit')){let f=124;while(e.offsetWidth>760&&f>60){f-=2;e.style.fontSize=f+'px'}}})</script>"
import re
def _contour(h):
    # règle nov. 2026 : blocs avec contour noir + ombre en biais
    return re.sub(r'box-shadow:0 (\d+)px 0 #121212', lambda m: f'border:5px solid #121212;box-shadow:{max(5,round(int(m.group(1))*0.6))}px {m.group(1)}px 0 #121212', h)
for k, lst in P.items():
    for i, h in enumerate(lst, 1):
        open(f'{OUT}/{k}-{i}.html', 'w').write(_contour(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{h}{FITJS}</body></html>'))
print('ok')
