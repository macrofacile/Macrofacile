# ---------- helpers ----------
def T(x, y, txt, size=30, col='#121212', w=700):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="F" font-weight="{w}" font-size="{size}" fill="{col}" stroke="none">{txt}</text>'
def harrow(x, y):
    return f'<path d="M{x-18} {y-14} H{x+6} V{y-30} L{x+34} {y} L{x+6} {y+30} V{y+14} H{x-18} Z" fill="#121212" stroke="none"/>'
def ill(svg, dx=0, dy=0):
    return f'<div style="display:flex;justify-content:center;transform:translate({dx}px,{dy}px)">{svg}</div>'
def _circ(bg, path, stroke='#fff'):
    return f'<div class="ic" style="background:{bg}"><svg width="56" height="56" viewBox="0 0 64 64" fill="none" stroke="{stroke}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">{path}</svg></div>'
def down(title, sub, bg):
    return f'<div class="row" style="background:{bg}">{_circ("#FF6B6B","<path d=\'M32 12 V50 M18 36 L32 50 L46 36\'/>")}<div class="rt"><b>{title}</b><span>{sub}</span></div></div>'
def upr(title, sub, bg):
    return f'<div class="row" style="background:{bg}">{_circ("#2FB36B","<path d=\'M32 52 V14 M18 28 L32 14 L46 28\'/>")}<div class="rt"><b>{title}</b><span>{sub}</span></div></div>'
def okrow(title, sub, bg, kind='ok'):
    p = "<path d='M16 34 L28 46 L50 20'/>" if kind == 'ok' else "<path d='M18 18 L46 46 M46 18 L18 46'/>"
    return f'<div class="row" style="background:{bg}">{_circ("#2FB36B" if kind=="ok" else "#FF6B6B", p)}<div class="rt"><b>{title}</b><span>{sub}</span></div></div>'
def result(txt, bg=Y):
    return f'<p class="big" style="font-size:48px;margin-top:6px"><span class="hl" style="background:{bg}">{txt}</span></p>'
def tile(icon, who, verb, ex, bg, rot=0):
    return (f'<div style="background:{bg};border:5px solid {K};border-radius:30px;box-shadow:0 9px 0 {K};padding:16px 18px 20px;transform:rotate({rot}deg);display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center">'
            f'{ic(icon) if icon else ""}<b style="font-size:38px;line-height:1.05">{who}</b><span style="background:{K};color:#fff;border-radius:999px;padding:4px 18px 8px;font-weight:600;font-size:26px">{verb}</span>'
            f'<span style="font-size:28px;line-height:1.2">{ex}</span></div>')
def nextpost(n, title):
    lab = 'Bonus' if n == 'B' else f'Partie {n}/2'
    return (f'<div style="background:{K};color:#fff;border-radius:30px;padding:18px 30px 22px;display:flex;align-items:center;justify-content:space-between;gap:20px;transform:rotate(-1deg)">'
            f'<div style="display:flex;flex-direction:column;gap:6px"><span style="color:{Y};font-weight:700;font-size:30px">À suivre · {lab}</span><span style="font-weight:600;font-size:40px;line-height:1.1">{title}</span></div><span style="font-weight:700;font-size:64px;color:{Y}">→</span></div>')
quizblock = f'<div style="background:{K};color:#fff;border-radius:30px;padding:16px 30px 20px;display:flex;align-items:center;justify-content:space-between;gap:20px;transform:rotate(-1deg)"><div style="display:flex;flex-direction:column;gap:6px"><span style="color:{Y};font-weight:700;font-size:30px">Teste-toi · quiz gratuit</span><span style="font-weight:600;font-size:42px;line-height:1.1">macrofacile.fr</span></div><span style="font-weight:700;font-size:64px;color:{Y}">→</span></div>'
def grid2(*cells):
    return f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px 26px">{"".join(cells)}</div>'
MID = 'class="mid" style="gap:24px;margin:6px 0 0;flex:1;justify-content:space-evenly"'
P = {}
