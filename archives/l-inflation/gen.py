import os, sys, json
TH = sys.argv[1] if len(sys.argv) > 1 else '#C9F2DF'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'slides'
os.makedirs(OUT, exist_ok=True)
THEME='L\'INFLATION'
NPARTS=2
K = '#121212'; Y = '#FFFFFF'; GP = '#BDEFC9'; RP = '#FFC9C9'; VP = '#DCD3FF'; BP = '#CDE6FF'; OP = '#FFE0B8'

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

THERMO = '''<svg width="{w}" viewBox="0 0 160 260" fill="none" stroke="#121212" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
<path d="M60 30 a20 20 0 0 1 40 0 V170 a36 36 0 1 1 -40 0 Z" fill="#fff"/><path d="M80 60 V190" stroke="#FF6B6B" stroke-width="18"/><circle cx="80" cy="200" r="26" fill="#FF6B6B"/>
<path d="M108 60 H124 M108 90 H120 M108 120 H124 M108 150 H120" stroke-width="5"/></svg>'''
SEESAW = '''<svg width="{w}" viewBox="0 0 420 200" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<path d="M180 190 L210 140 L240 190 Z" fill="#FFB870"/><path d="M10 190 H410"/>
<g transform="rotate(-14 210 140)"><rect x="30" y="130" width="360" height="14" rx="6" fill="#fff"/>
<rect x="44" y="64" width="130" height="62" rx="12" fill="#BDEFC9"/><text x="109" y="104" text-anchor="middle" font-family="F" font-weight="700" font-size="24" fill="#121212" stroke="none">chômage ↓</text>
<rect x="246" y="64" width="130" height="62" rx="12" fill="#FF9E9E"/><text x="311" y="104" text-anchor="middle" font-family="F" font-weight="700" font-size="24" fill="#121212" stroke="none">prix ↑</text></g></svg>'''
DOWNCHART = '''<svg width="{w}" viewBox="0 0 410 220" fill="none" stroke="#121212" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
<path d="M30 16 V196 H395"/><path d="M40 50 L110 70 L170 100 L230 120 L300 160 L380 186" stroke="#5B8DEF" stroke-width="12"/>
<path d="M356 190 L384 188 L374 162" stroke="#5B8DEF" stroke-width="12"/><text x="230" y="40" text-anchor="middle" font-family="F" font-weight="700" font-size="22" fill="#121212" stroke="none">les prix baissent…</text></svg>'''
WAIT = '''<svg width="{w}" viewBox="0 0 360 170" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<circle cx="70" cy="56" r="26" fill="#FFE0B8"/><path d="M30 166 c0-56 80-56 80 0" fill="#CDE6FF"/>
<rect x="140" y="20" width="200" height="72" rx="18" fill="#fff"/><path d="M160 92 L148 112 L180 92" fill="#fff"/>
<text x="240" y="66" text-anchor="middle" font-family="F" font-weight="700" font-size="26" fill="#121212" stroke="none">j'attends…</text>
<rect x="190" y="112" width="120" height="50" rx="10" fill="#FFB870"/><text x="250" y="145" text-anchor="middle" font-family="F" font-weight="700" font-size="22" fill="#121212" stroke="none">-10 % ?</text></svg>'''
FLOOR = '''<svg width="{w}" viewBox="0 0 300 200" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<path d="M150 20 V140 M126 116 L150 140 L174 116" stroke="#5B8DEF" stroke-width="11"/>
<rect x="20" y="150" width="260" height="40" rx="10" fill="#121212"/><text x="150" y="179" text-anchor="middle" font-family="F" font-weight="700" font-size="24" fill="#FFD166" stroke="none">taux : 0 % plancher</text></svg>'''

EXPECT = '''<svg width="{w}" viewBox="0 0 440 220" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<circle cx="80" cy="140" r="28" fill="#FFE0B8"/><path d="M36 216 c0-60 88-60 88 0" fill="#CDE6FF"/>
<circle cx="132" cy="96" r="8" fill="#fff"/><circle cx="156" cy="72" r="12" fill="#fff"/>
<path d="M180 70 c-10-40 40-60 70-40 c20-30 80-20 90 10 c40 0 60 50 20 70 c10 40-50 60-80 40 c-30 30-90 20-90-10 c-30 0-40-50-10-70 Z" fill="#fff"/>
<g transform="translate(-16 2) rotate(-8 270 80)"><path d="M214 70 L238 50 H312 V100 H238 Z" fill="#FFB870"/><circle cx="234" cy="75" r="6" fill="#fff"/>
<text x="276" y="84" text-anchor="middle" font-family="F" font-weight="700" font-size="24" fill="#121212" stroke="none">prix</text></g>
<path d="M314 108 V82 H300 L322 52 L344 82 H330 V108 Z" fill="#FF6B6B" stroke-width="6"/></svg>'''

SLIDER = '''<svg width="{w}" viewBox="0 0 420 230" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<rect x="150" y="14" width="56" height="196" rx="28" fill="#fff"/>
<text x="120" y="40" text-anchor="end" font-family="F" font-weight="700" font-size="22" fill="#121212" stroke="none">4 %</text>
<text x="120" y="96" text-anchor="end" font-family="F" font-weight="700" font-size="22" fill="#121212" stroke="none">2 %</text>
<text x="120" y="190" text-anchor="end" font-family="F" font-weight="700" font-size="26" fill="#121212" stroke="none">0 %</text>
<path d="M134 34 H146 M134 90 H146 M134 184 H146" stroke-width="5"/>
<rect x="138" y="164" width="80" height="40" rx="12" fill="#5B8DEF"/>
<text x="178" y="192" text-anchor="middle" font-family="F" font-weight="700" font-size="18" fill="#fff" stroke="none">taux</text>
<g transform="translate(290 120)"><path d="M-22 0 V-22 a22 22 0 0 1 44 0 V0" stroke-width="8"/><rect x="-36" y="0" width="72" height="60" rx="12" fill="#FFB870"/><circle cx="0" cy="26" r="7" fill="#121212"/><path d="M0 30 V44" stroke-width="6"/></g>
<text x="290" y="216" text-anchor="middle" font-family="F" font-weight="700" font-size="22" fill="#121212" stroke="none">bloqué !</text></svg>'''

GAUGE2 = '''<svg width="{w}" viewBox="0 -30 400 300" fill="none" stroke="#121212" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
<path d="M40 200 A160 160 0 0 1 120 61" stroke="#5B8DEF" stroke-width="34"/>
<path d="M120 61 A160 160 0 0 1 280 61" stroke="#7FDDB5" stroke-width="34"/>
<path d="M280 61 A160 160 0 0 1 360 200" stroke="#FF6B6B" stroke-width="34"/>
<path d="M22 200 A178 178 0 0 1 378 200" stroke-width="5"/><path d="M58 200 A142 142 0 0 1 342 200" stroke-width="5"/>
<path d="M200 200 L214 74" stroke-width="10"/><circle cx="200" cy="200" r="18" fill="#121212"/>
<text x="40" y="258" text-anchor="middle" font-family="F" font-weight="700" font-size="24" fill="#121212" stroke="none">prix ↓</text>
<text x="200" y="-4" text-anchor="middle" font-family="F" font-weight="700" font-size="28" fill="#121212" stroke="none">2 %</text>
<text x="360" y="258" text-anchor="middle" font-family="F" font-weight="700" font-size="24" fill="#121212" stroke="none">trop ↑</text></svg>'''

# ---------- PARTIE 1 ----------
F = lambda n, t=6: foot('PARTIE 1', n, t)
P['p1'] = [
 cover(1, 'Pourquoi les prix montent ?'),
 slide(f'''<div class="tag">C'est quoi, l'inflation ?</div><div class="mid" style="gap:40px;margin:auto 0">
{ill(CART.format(w=320),0,0)}
<p class="big" style="font-size:54px">Quand <span class="hl">presque tous les prix</span><br>montent en même temps</p>
{row('euro','Ex. : ton caddie','100 € l\'an dernier, 105 € cette année',Y)}
{result('→ c\'est 5 % d\'inflation')}</div>''', F(2)),
 slide(f'''<div class="tag">D'où ça vient ?</div><div class="mid" style="gap:30px;margin:auto 0">
{ill(THERMO.format(w=130),0,0)}
{row('menage','Tout le monde veut acheter','les magasins n\'arrivent plus à suivre → ils montent leurs prix',BP)}
{row('usine','Les coûts augmentent','pétrole, matières premières, salaires…',OP)}
{result('→ trop de demande ou des coûts plus chers')}</div>''', F(3)),
 slide(f'''<div class="tag">On ne peut pas tout avoir</div><div class="mid" style="gap:60px;margin:auto 0">
{ill(SEESAW.format(w=600),0,0)}
<p class="big" style="font-size:50px">Quand le chômage baisse,<br><span class="hl">les prix ont tendance à monter</span></p>
{row('menage','Les entreprises se battent pour recruter','elles augmentent les salaires… puis leurs prix',VP)}</div>''', F(4)),
 slide(f'''<div class="tag">Pourquoi la BCE freine ?</div><div class="mid" style="gap:30px;margin:auto 0">
{upr('Les prix montent trop vite','au-dessus de 2 % par an, son objectif',OP)}<div class="arrow">↓</div>
{upr('La BCE monte ses taux d\'intérêt','les crédits coûtent plus cher',BP).replace('#FF6B6B','#7FDDB5')}<div class="arrow">↓</div>
{down('On achète moins, les prix se calment','mais un peu plus de chômage, pendant un temps',VP)}
{result('→ calmer les prix a un prix : l\'emploi')}</div>''', F(5)),
 slide(f'''<div class="tag">Ce que tout le monde attend</div><div class="mid" style="gap:36px;margin:auto 0">
{ill(EXPECT.format(w=600),0,0)}
<p class="big" style="font-size:50px">Si tout le monde <span class="hl">s'attend</span><br>à ce que les prix montent…</p>
<p class="txt" style="font-size:38px">les salariés demandent plus, les magasins<br>montent leurs prix… <b>et ça arrive vraiment.</b></p>
{nextpost(2,'Et si les prix baissent ?')}</div>''', F(6)),
]

# ---------- PARTIE 2 ----------
F = lambda n, t=6: foot('PARTIE 2', n, t)
P['p2'] = [
 cover(2, 'Et si les prix baissent ?'),
 slide(f'''<div class="tag">La déflation</div><div class="mid" style="gap:70px;margin:auto 0">
{ill(DOWNCHART.format(w=680),0,0)}
<p class="big" style="font-size:62px">Des prix qui baissent…<br><span class="hl">bonne nouvelle ?</span></p>
<p class="txt" style="font-size:50px;line-height:1.4">Pas vraiment.<br><b>Ça peut devenir un piège.</b></p></div>''', F(2)),
 slide(f'''<div class="tag">Le piège</div><div class="mid" style="gap:22px;margin:auto 0">
{ill(WAIT.format(w=420),0,0)}
{down('Emma attend pour acheter','« le mois prochain, ce sera moins cher »',BP)}<div class="arrow">↓</div>
{down('Les magasins vendent moins','ils baissent encore leurs prix… et licencient',OP)}<div class="arrow">↓</div>
{result('→ les prix baissent encore : le cercle vicieux')}</div>''', F(3)),
 slide(f'''<div class="tag">Pourquoi la BCE est coincée</div><div class="mid" style="gap:44px;margin:auto 0">
{ill(SLIDER.format(w=600),0,0)}
<p class="big" style="font-size:50px">Elle ne peut pas descendre<br><span class="hl">ses taux sous 0 %</span></p>
{row('etat','Son outil principal ne marche plus','elle ne peut plus relancer l\'économie en baissant ses taux',VP)}</div>''', F(4)),
 slide(f'''<div class="tag">Les salaires ne baissent pas</div><div class="mid" style="gap:36px;margin:auto 0">
{ill(SLIP.format(w=240),0,0)}
{row('menage','Personne n\'accepte une baisse de salaire','même si les prix baissent',Y)}
{row('usine','Alors les entreprises font autrement','elles embauchent moins, voire licencient',OP)}
{result('→ c\'est pour ça que la déflation fait mal à l\'emploi')}</div>''', F(5)),
 slide(f'''<div class="tag">À retenir</div><div class="mid" style="gap:64px;margin:auto 0">
{ill(GAUGE2.format(w=440),0,0)}
<p class="big" style="font-size:60px">Le bon niveau,<br>c'est <span class="hl">environ 2 % par an</span></p>
<p class="txt" style="font-size:44px;line-height:1.5">Trop d'inflation → ton salaire <b>achète moins</b>.<br>Des prix qui baissent → <b>l'économie se bloque</b>.</p>
{nextpost('B','Pourquoi la BCE veut que les prix montent ?').replace(f'Partie B/{NPARTS}','Bonus')}</div>''', F(6)),
]

# ---------- BONUS ----------
TARGET = '''<svg width="{w}" viewBox="0 0 220 220" fill="none" stroke="#121212" stroke-width="7"><circle cx="110" cy="110" r="96" fill="#FF6B6B"/><circle cx="110" cy="110" r="68" fill="#fff"/><circle cx="110" cy="110" r="40" fill="#FF6B6B"/>
<circle cx="110" cy="110" r="34" fill="#fff"/><text x="110" y="122" text-anchor="middle" font-family="F" font-weight="700" font-size="32" fill="#121212" stroke="none">2 %</text></svg>'''
MELT = '''<svg width="{w}" viewBox="0 0 420 180" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<rect x="20" y="40" width="150" height="110" rx="14" fill="#7FDDB5"/><text x="95" y="104" text-anchor="middle" font-family="F" font-weight="700" font-size="30" fill="#121212" stroke="none">1 000 €</text>
<path d="M190 95 H234 M220 81 L234 95 L220 109" stroke-width="7"/>
<rect x="254" y="78" width="150" height="72" rx="14" fill="#FFE3C2"/><text x="329" y="122" text-anchor="middle" font-family="F" font-weight="700" font-size="28" fill="#121212" stroke="none">≈ 615 €</text>
<text x="329" y="60" text-anchor="middle" font-family="F" font-weight="700" font-size="18" fill="#121212" stroke="none">dans 10 ans à 5 %</text></svg>'''
F = lambda n, t=5: foot('', n, t, bonus=True)
P['bonus'] = [
 cover(0, 'Pourquoi la BCE veut<br>que les prix montent ?', dark=True).replace('white-space:nowrap">Pourquoi','white-space:normal;text-align:center">Pourquoi'),
 slide(f'''<div class="tag">Un objectif, pas une limite</div><div class="mid" style="gap:40px;margin:auto 0">
{ill(TARGET.format(w=240),0,0)}
<p class="big" style="font-size:52px">La BCE <span class="hl">vise</span> 2 % par an</p>
{row('etat','Pour tous les pays de l\'euro','la France ne le choisit pas seule',BP)}
{row('up','Ça peut dépasser','en 2022, les prix ont monté de plus de 5 %',OP)}</div>''', F(2)),
 slide(f'''<div class="tag">Plus d'inflation = plus riche ?</div><div class="mid" style="gap:36px;margin:auto 0">
{ill(CART.format(w=300),0,0)}
{upr('Emma : salaire +5 %','2 000 € → 2 100 €',GP).replace('#FF6B6B','#7FDDB5')}
{upr('Ses courses : +5 %','100 € → 105 €',OP)}
{result('→ elle achète exactement pareil qu\'avant')}
<p class="txt" style="font-size:36px">Les chiffres grossissent,<br><b>pas ce qu'on peut acheter.</b></p></div>''', F(3)),
 slide(f'''<div class="tag">Et à 5 % par an ?</div><div class="mid" style="gap:30px;margin:auto 0">
{ill(MELT.format(w=560),0,0)}
{row('menage','Les salaires suivent en retard','augmentés 1 fois par an, les prix tous les mois',VP)}
{row('pourcent','Les crédits coûtent plus cher','les banques prêtent à 7-8 % pour suivre',BP)}
{row('up','Ça peut s\'emballer','5 % devient vite 8 %, puis 12 %…',OP)}</div>''', F(4)),
 slide(f'''<div class="tag">Alors pourquoi 2 % ?</div><div class="mid" style="gap:36px;margin:auto 0">
<div class="card" style="background:{GP};gap:10px"><b style="font-size:46px">Pas 0 %</b><span style="font-size:36px;font-weight:500">trop près du piège de la déflation</span></div>
<div class="card" style="background:{OP};gap:10px"><b style="font-size:46px">Pas 5 %</b><span style="font-size:36px;font-weight:500">ton argent fond, les prix deviennent instables</span></div>
{result('→ 2 % : assez pour éviter la déflation, assez bas pour ne presque pas le sentir')}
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

# YFIX : sur fond jaune, textes jaunes des blocs noirs restent jaunes
import glob as _g
for _f in _g.glob(f'{OUT}/*.html'):
    _h=open(_f).read().replace('color:#FFFFFF','color:#FFD166');open(_f,'w').write(_h)
# couvertures : pastille Partie et sticker BONUS en jaune comme les autres thèmes
for _f in _g.glob(f'{OUT}/*-1.html'):
    _h=open(_f).read().replace('background:#FFFFFF;color:#121212;border:5px solid #121212;','background:#FFD166;color:#121212;border:5px solid #121212;').replace('background:#FFFFFF;border:5px solid #121212;','background:#FFD166;border:5px solid #121212;')
    open(_f,'w').write(_h)
