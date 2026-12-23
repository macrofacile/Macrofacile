# ---------- illustrations thème LES MARCHÉS FINANCIERS ----------
SK = '#FFE0C2'
def person(cx, y, sc=1, shirt='#7FA7E8', hair='#6B3F24', girl=False):
    g = []
    if girl:
        g.append(f'<path d="M-58 30 C-62 -20 -30 -48 0 -48 C30 -48 62 -20 58 30 C60 70 54 96 40 104 L-40 104 C-54 96 -60 70 -58 30 Z" fill="{hair}"/>')
    g.append(f'<path d="M-90 196 C-90 138 -56 112 0 112 C56 112 90 138 90 196 Z" fill="{shirt}"/>')
    g.append(f'<rect x="-14" y="94" width="28" height="22" fill="{SK}" stroke-width="5"/>')
    g.append(f'<ellipse cx="0" cy="44" rx="52" ry="50" fill="{SK}"/>')
    if girl:
        g.append(f'<path d="M-50 34 C-52 -8 -24 -22 0 -22 C26 -22 52 -8 50 34 C40 18 26 10 14 10 C8 20 -4 24 -14 18 C-26 12 -38 20 -50 34 Z" fill="{hair}"/>')
    else:
        g.append(f'<path d="M-48 30 C-54 -6 -30 -20 0 -20 C30 -20 54 -6 48 30 C44 16 40 10 34 8 C20 14 -20 14 -34 8 C-40 10 -44 16 -48 30 Z" fill="{hair}"/>')
    for x in (-18, 18):
        g.append(f'<ellipse cx="{x}" cy="50" rx="6.5" ry="8.5" fill="#121212" stroke="none"/><circle cx="{x+2}" cy="47" r="2.4" fill="#fff" stroke="none"/>')
    g.append(f'<path d="M-30 36 q8 -6 16 -2 M14 34 q8 -4 16 2" stroke-width="{4 if girl else 6}" fill="none"/>')
    if girl:
        g.append('<ellipse cx="-30" cy="68" rx="9" ry="5" fill="#FF8FA3" opacity=".7" stroke="none"/><ellipse cx="30" cy="68" rx="9" ry="5" fill="#FF8FA3" opacity=".7" stroke="none"/>')
    g.append('<path d="M-12 74 q12 12 24 0" stroke-width="5" fill="#fff"/>')
    return f'<g transform="translate({cx} {y}) scale({sc})">{"".join(g)}</g>'
def emma(cx, y, sc=1, shirt='#FF8FA3'): return person(cx, y, sc, shirt, '#6B3F24', True)
def note(x, y, val, s=1, rot=0, col='#9FE3B0'):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-70" y="-38" width="140" height="76" rx="10" fill="{col}"/>'
            f'<rect x="-56" y="-26" width="112" height="52" rx="8" fill="#fff" stroke-width="4"/>' + T(0, 12, val, 34) + '</g>')
def coin(x, y, s=1, txt='€'):
    return f'<g transform="translate({x} {y}) scale({s})"><circle r="26" fill="#FFD166"/><circle r="17" fill="none" stroke="#C99A2E" stroke-width="4"/>' + T(0, 9, txt, 24) + '</g>'
def calendar(x, y, s=1, txt='1 an'):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-56" y="-50" width="112" height="104" rx="14" fill="#fff"/>'
            '<path d="M-56 -50 H56 V-18 H-56 Z" fill="#FF6B6B"/><path d="M-30 -62 V-38 M30 -62 V-38" stroke-width="8"/>' + T(0, 30, txt, 30) + '</g>')
def P_CHOIX(w):
    inner = (p_card(10, 10, 410, 380, '#E3F7E9') + p_card(460, 10, 410, 380, '#FFF1DC')
      + T(215, 62, "aujourd'hui", 34) + T(665, 62, 'dans 1 an', 34)
      + emma(120, 130, .62) + note(300, 180, '100 €', 1.05, -6) + note(300, 262, '+3 €', .8, 4, '#FFD166')
      + calendar(560, 200, 1) + note(750, 200, '100 €', 1.05, 6)
      + p_label(215, 348, 260, '103 € dans 1 an', '#BDEFC9', 28) + p_label(665, 348, 200, '100 €', '#FFE0B8', 28))
    return _svg(w, '0 0 890 410', inner)
def bank_building(x, y, s=1, label='ÉTAT', col='#CDE6FF'):
    return (f'<g transform="translate({x} {y}) scale({s})">{shadow(0, 104, 120, 12)}'
            f'<path d="M-110 -30 L0 -100 L110 -30 Z" fill="{col}"/><rect x="-110" y="-30" width="220" height="18" fill="#fff"/>'
            + ''.join(f'<rect x="{-92+i*48}" y="-12" width="24" height="96" fill="#fff"/>' for i in range(5))
            + '<rect x="-120" y="84" width="240" height="20" rx="4" fill="#C9D2DE"/>' + T(0, -46, label, 26) + '</g>')
def bond_paper(x, y, s=1, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-74" y="-50" width="148" height="100" rx="8" fill="#FFFBF0"/>'
            '<rect x="-64" y="-40" width="128" height="80" rx="4" stroke="#D9B26A" stroke-width="3"/>' + T(0, -8, 'OBLIGATION', 20) + T(0, 26, '100 €', 26) + '</g>')
def P_PRET(w):
    a1 = '<path d="M300 118 H500" stroke-width="7"/><path d="M490 102 L514 118 L490 134 Z" fill="#121212"/>'
    a2 = '<path d="M520 262 H320" stroke-width="7"/><path d="M330 246 L306 262 L330 278 Z" fill="#121212"/>'
    inner = (person(150, 110, .78, '#7FA7E8') + bank_building(700, 170, 1.0, 'ÉTAT')
      + a1 + note(400, 76, '100 €', .7) + T(400, 156, 'tu prêtes', 26)
      + a2 + bond_paper(400, 224, .62, -4) + coin(490, 226, .8) + T(410, 320, 'intérêts + remboursement', 24))
    return _svg(w, '0 0 880 340', inner)
def seesaw(x, y, s=1, tilt=-14, left='taux', right='prix', lc='#FFC9C9', rc='#CDE6FF'):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 110 L0 30 L40 110 Z" fill="#FFD166"/>'
            f'<g transform="rotate({tilt} 0 26)"><rect x="-300" y="14" width="600" height="24" rx="10" fill="#C98F55"/>'
            + p_label(-210, -26, 220, left, lc, 40) + p_label(210, -26, 220, right, rc, 40) + '</g></g>')
def P_SEESAW(w):
    return _svg(w, '0 0 820 240', seesaw(410, 110, 1, 14, 'taux ↑', 'prix ↓'))
def mini_chart(x0, y0, pts, col):
    path = 'M' + ' L'.join(f'{x0+40+i*72} {y0+250-p}' for i, p in enumerate(pts))
    dots = ''.join(f'<circle cx="{x0+40+i*72}" cy="{y0+250-p}" r="9" fill="{col}" stroke-width="4"/>' for i, p in enumerate(pts))
    labs = ''.join(T(x0+40+i*72, y0+290, l, 20) for i, l in enumerate(['3 mois', '2 ans', '5 ans', '10 ans', '30 ans']))
    return (f'<path d="M{x0+10} {y0+40} V{y0+262} H{x0+360}" stroke-width="5"/>'
            f'<path d="{path}" stroke="{col}" stroke-width="10" fill="none"/>{dots}{labs}')
def P_COURBE(w):
    inner = (p_card(10, 10, 420, 400, '#E3F7E9') + p_card(470, 10, 420, 400, '#FFE3E3')
      + T(220, 58, 'normale', 34) + T(680, 58, 'inversée', 34)
      + '<g transform="translate(30 50)">' + mini_chart(0, 0, [60, 100, 130, 155, 170], '#2FB36B') + '</g>'
      + '<g transform="translate(490 50)">' + mini_chart(0, 0, [170, 150, 120, 95, 80], '#E5484D') + '</g>')
    return _svg(w, '0 0 900 420', inner)
def P_CHOIX(w):
    def rowline(y, lab, start, end, endcol, mid, win):
        g = (p_card(10, y, 870, 170, '#fff')
             + f'<circle cx="62" cy="{y+85}" r="34" fill="{"#FFD166" if lab=="A" else "#CDE6FF"}"/>' + T(62, y+97, lab, 36))
        if start: g += note(200, y+85, start, .9)
        else: g += T(200, y+96, '—', 40, '#9A9A9A')
        g += f'<path d="M290 {y+85} H560" stroke-width="7" stroke-dasharray="{"0" if start else "14 12"}"/><path d="M552 {y+69} L578 {y+85} L552 {y+101} Z" fill="#121212"/>'
        g += T(425, y+70, mid, 26)
        g += note(690, y+85, end, 1.0, 0, endcol)
        if win: g += f'<g transform="translate(820 {y+85})"><circle r="32" fill="#2FB36B"/><path d="M-14 0 L-4 12 L16 -12" stroke="#fff" stroke-width="8"/></g>'
        return g
    inner = (T(200, 40, "aujourd'hui", 32) + T(690, 40, 'dans 1 an', 32)
      + rowline(60, 'A', '100 €', '103 €', '#FFD166', 'placés à 3 %', True)
      + rowline(260, 'B', None, '100 €', '#9FE3B0', 'tu attends', False))
    return _svg(w, '0 0 890 450', inner)
def P_SEESAW(w):
    return _svg(w, '0 0 820 290', seesaw(410, 160, 1, 14, 'taux ↑', 'prix ↓'))
def P_CHOIX(w):
    def rowline(y, lab, end, endcol, mid, dash, bg):
        return (p_card(10, y, 870, 170, bg) + T(110, y+96, lab, 30)
                + note(290, y+85, '100 €', .95)
                + f'<path d="M370 {y+85} H580" stroke-width="7" stroke-dasharray="{dash}"/><path d="M572 {y+69} L598 {y+85} L572 {y+101} Z" fill="#121212"/>'
                + T(475, y+68, mid, 26) + note(720, y+85, end, 1.05, 0, endcol))
    inner = (T(290, 40, "aujourd'hui", 32) + T(720, 40, 'dans 1 an', 32)
      + rowline(60, 'tu places', '103 €', '#FFD166', '+ 3 % d’intérêts', '0', '#E3F7E9')
      + rowline(260, 'tu gardes', '100 €', '#9FE3B0', 'rien ne bouge', '14 12', '#fff'))
    return _svg(w, '0 0 890 450', inner)
def shopfront(x, y, s=1, name='ENTREPRISE'):
    tiles = ''.join(f'<rect x="{-150+(i%5)*60}" y="{-60+(i//5)*60}" width="60" height="60" fill="{"#FF8FA3" if i==7 else "#FFF6E5"}" stroke-width="4"/>' for i in range(10))
    return (f'<g transform="translate({x} {y}) scale({s})">{shadow(0, 76, 170, 12)}'
            f'<rect x="-170" y="-140" width="340" height="56" rx="10" fill="#fff"/>' + T(0, -102, name, 28)
            + '<rect x="-160" y="-84" width="320" height="16" fill="#7FA7E8"/>' + tiles + '<path d="M-160 60 H160" stroke-width="6"/></g>')
def P_ACTION(w):
    inner = (shopfront(250, 190, 1.0, 'MON ENTREPRISE')
      + '<path d="M300 140 C380 80 470 80 520 120" stroke-width="5" stroke-dasharray="10 10" fill="none"/>'
      + p_label(640, 120, 250, 'ton action', '#FF8FA3', 32)
      + coin(560, 250, 1.2) + coin(610, 270, 1.0) + p_label(730, 260, 190, 'dividende', '#FFD166', 30))
    return _svg(w, '0 0 880 300', inner)
def crystal(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">{shadow(0, 120, 110, 12)}'
            '<path d="M-80 120 L-60 70 H60 L80 120 Z" fill="#C98F55"/>'
            '<circle cx="0" cy="-10" r="92" fill="#DCD3FF"/><path d="M-50 -60 a70 70 0 0 1 40 -26" stroke="#fff" stroke-width="10" fill="none"/>'
            '<path d="M-56 30 L-20 0 L6 18 L50 -36" stroke="#2FB36B" stroke-width="10" fill="none"/><path d="M30 -38 L54 -40 L52 -16" stroke="#2FB36B" stroke-width="10" fill="none"/></g>')
def P_DEMAIN(w):
    inner = (p_card(10, 10, 380, 300, '#fff') + T(200, 60, "aujourd'hui", 32) + T(200, 170, 'déjà dans', 30, '#9A9A9A') + T(200, 210, 'le prix', 30, '#9A9A9A')
      + '<path d="M410 160 H470 V134 L520 172 L470 210 V184 H410 Z" fill="#FFD166" stroke-width="6"/>'
      + crystal(680, 150, .95) + T(680, 300, 'ce que le marché prévoit', 28))
    return _svg(w, '0 0 880 320', inner)
def phone_news(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-120" y="-180" width="240" height="360" rx="34" fill="#2B2D42"/>'
            '<rect x="-104" y="-160" width="208" height="320" rx="18" fill="#fff" stroke-width="4"/>'
            '<rect x="-90" y="-140" width="180" height="96" rx="12" fill="#BDEFC9" stroke-width="4"/>' + T(0, -106, 'Bénéfices', 24) + T(0, -70, 'record !', 26)
            + '<rect x="-90" y="-30" width="180" height="96" rx="12" fill="#FFC9C9" stroke-width="4"/>' + T(0, 4, 'Prévisions', 24) + T(0, 40, 'en baisse', 26)
            + '<path d="M-60 140 H60" stroke-width="6"/></g>')
def chart_down(x, y, s=1, col='#E5484D', up=False):
    pts = [(0, 40), (60, 20), (120, 60), (180, 110), (240, 150)] if not up else [(0, 150), (60, 120), (120, 130), (180, 70), (240, 30)]
    path = 'M' + ' L'.join(f'{a} {b}' for a, b in pts)
    ax, ay = pts[-1]
    head = f'<path d="M{ax-26} {ay-6} L{ax} {ay} L{ax-4} {ay-28}" stroke="{col}" stroke-width="10" fill="none"/>' if not up else f'<path d="M{ax-28} {ay-2} L{ax} {ay} L{ax-6} {ay+26}" stroke="{col}" stroke-width="10" fill="none"/>'
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-30" y="-20" width="300" height="210" rx="16" fill="#fff"/>'
            f'<path d="{path}" stroke="{col}" stroke-width="10" fill="none"/>{head}</g>')
def P_ANNONCE(w):
    inner = (phone_news(200, 190, .95) + '<path d="M340 190 H400 V164 L450 202 L400 240 V214 H340 Z" fill="#FFD166" stroke-width="6"/>'
      + chart_down(560, 110, 1.0) + T(680, 360, "l'action baisse", 30, '#E5484D'))
    return _svg(w, '0 0 880 380', inner)
def P_BCE(w):
    inner = (p_card(10, 10, 420, 360, '#FFE3E3') + p_card(470, 10, 420, 360, '#E3F7E9')
      + T(220, 56, "l'économie ralentit", 28) + T(680, 56, 'baisse par prudence', 28)
      + chart_down(110, 110, .8) + chart_down(570, 110, .8, '#2FB36B', True)
      + p_label(220, 320, 250, 'bourse ↓', '#FFC9C9', 32) + p_label(680, 320, 250, 'bourse ↑', '#BDEFC9', 32))
    return _svg(w, '0 0 900 380', inner)
def P_RISQUE(w):
    calm = 'M40 220 C120 200 200 190 340 170'
    wild = 'M500 230 L540 150 L580 200 L620 90 L660 240 L700 120 L740 170 L790 60'
    inner = (p_card(10, 10, 420, 330, '#CDE6FF') + p_card(470, 10, 420, 330, '#FFE0B8')
      + T(220, 56, "obligations d'État", 30) + T(680, 56, 'actions', 30)
      + f'<path d="{calm}" stroke="#3B6FD8" stroke-width="10" fill="none"/>' + f'<path d="{wild}" stroke="#E5484D" stroke-width="10" fill="none"/>'
      + p_label(220, 295, 300, 'calme, rapporte moins', '#fff', 26) + p_label(680, 295, 320, 'secoue, rapporte plus', '#fff', 26))
    return _svg(w, '0 0 900 350', inner)
def P_BULLE(w):
    pts = [(80, 300), (200, 275), (300, 230), (380, 160), (450, 70), (500, 60), (560, 170), (640, 260), (740, 285)]
    path = 'M' + ' L'.join(f'{a} {b}' for a, b in pts)
    inner = (p_card(10, 10, 860, 380)
      + '<circle cx="440" cy="120" r="110" fill="#BFE6FF" opacity=".55" stroke-dasharray="14 10"/><path d="M380 70 a70 70 0 0 1 40 -22" stroke="#fff" stroke-width="10" fill="none"/>'
      + f'<path d="M60 330 H840" stroke-width="5"/><path d="{path}" stroke="#E5484D" stroke-width="10" fill="none"/>'
      + p_label(110, 260, 160, '1995', '#fff', 28) + T(110, 228, '1 000', 30)
      + p_label(500, 34, 170, 'mars 2000', '#FFD166', 26) + T(620, 80, '5 048', 34)
      + p_label(760, 240, 170, 'oct. 2002', '#fff', 26) + T(760, 208, '1 114', 30)
      + T(440, 372, 'Nasdaq (actions des entreprises tech)', 26))
    return _svg(w, '0 0 880 400', inner)
def P_FUTUR(w):
    yrs = ['2027', '2028', '2029', '2030']
    g = ''
    for i, yv in enumerate(yrs):
        x = 420 + i*120
        g += coin(x, 120, 1.3) + T(x, 190, yv, 26)
    g += '<path d="M380 120 H300" stroke-width="7"/><path d="M310 104 L286 120 L310 136 Z" fill="#121212"/>'
    g += ('<g transform="translate(160 120) rotate(-8)"><path d="M-110 0 L-70 -50 H100 V50 H-70 Z" fill="#FF8FA3"/><circle cx="-62" cy="0" r="10" fill="#fff"/>'
          + T(20, -6, 'prix', 30) + T(20, 28, "aujourd'hui", 24) + '</g>')
    g += T(600, 240, 'dividendes attendus', 26, '#6b6b6b')
    return _svg(w, '0 0 880 260', g)
def bakery(x, y, s=1, cut=False, hl=-1, name='Chez Emma'):
    awn = ''.join(f'<path d="M{-150+i*50} -70 h50 v26 a25 25 0 0 1 -50 0 Z" fill="{"#FF8FA3" if i%2==0 else "#fff"}" stroke-width="5"/>' for i in range(6))
    body = '<rect x="-150" y="-70" width="300" height="190" fill="#FFF6E5"/>'
    if cut:
        body += ''.join(f'<rect x="{-150+(i%5)*60}" y="{-44+(i//5)*82}" width="60" height="82" fill="{"#FFD166" if i==hl else "none"}" stroke-width="4" stroke-dasharray="{"0" if i==hl else "8 6"}"/>' for i in range(10))
    else:
        body += '<rect x="-120" y="-20" width="110" height="80" rx="6" fill="#CDE6FF" stroke-width="5"/><rect x="30" y="-20" width="80" height="140" rx="6" fill="#C98F55" stroke-width="5"/>'
    return (f'<g transform="translate({x} {y}) scale({s})">{shadow(0, 124, 180, 12)}'
            f'<rect x="-160" y="-130" width="320" height="60" rx="10" fill="#fff"/>' + T(0, -88, name, 32) + body + awn
            + '<path d="M-170 120 H170" stroke-width="7"/></g>')
def P_BESOIN(w):
    inner = (bakery(200, 170, .9) + emma(390, 120, .6)
      + '<path d="M470 170 H540 V144 L590 182 L540 220 V194 H470 Z" fill="#FFD166" stroke-width="6"/>'
      + bakery(720, 170, .7, name='2e boutique').replace('fill="#FFF6E5"', 'fill="#fff" stroke-dasharray="10 8"')
      + p_label(720, 300, 200, '100 000 €', '#FFD166', 30))
    return _svg(w, '0 0 900 330', inner)
def P_PIECES(w):
    inner = (bakery(250, 180, 1.0, cut=True, hl=3)
      + '<path d="M300 110 C420 40 520 60 560 110" stroke-width="5" stroke-dasharray="10 10" fill="none"/>'
      + person(660, 110, .62, '#7FA7E8') + p_label(660, 260, 220, '1 action', '#FFD166', 32)
      + T(660, 300, '= 1 morceau sur 10', 26))
    return _svg(w, '0 0 880 330', inner)
def P_DIVIDENDE(w):
    piles = ''.join(coin(150 + i*66, 250, .9) + coin(150 + i*66, 226, .9) for i in range(10))
    inner = (p_card(10, 10, 860, 120, '#FFF6E5') + T(440, 62, 'Bénéfice de l’année : 20 000 €', 34) + T(440, 102, 'Emma en garde la moitié, partage 10 000 €', 26, '#6b6b6b')
      + piles + '<rect x="378" y="188" width="72" height="90" rx="12" fill="none" stroke="#E5484D" stroke-width="6"/>'
      + p_label(414, 320, 260, 'ta part : 1 000 €', '#FFD166', 28))
    return _svg(w, '0 0 880 350', inner)
def crowd(x, y, n, col, s=.3):
    return ''.join(person(x + i*56, y, s, col) for i in range(n))
def P_OFFRE(w):
    inner = (p_card(10, 10, 420, 360, '#E3F7E9') + p_card(470, 10, 420, 360, '#FFE3E3')
      + T(220, 56, 'beaucoup veulent acheter', 26) + T(680, 56, 'beaucoup veulent vendre', 26)
      + crowd(80, 90, 6, '#7FDDB5') + crowd(540, 90, 6, '#FF9E9E')
      + p_label(220, 250, 220, 'prix ↑', '#BDEFC9', 40) + p_label(680, 250, 220, 'prix ↓', '#FFC9C9', 40)
      + T(220, 330, 'les clients se bousculent', 24, '#3d3d3d') + T(680, 330, 'un concurrent ouvre à côté', 24, '#3d3d3d'))
    return _svg(w, '0 0 900 380', inner)
def screen_ticker(x, y, s=1):
    rows = [('ENTREPRISE A', '+1,2 %', '#2FB36B'), ('ENTREPRISE B', '−0,8 %', '#E5484D'), ('ENTREPRISE C', '+0,4 %', '#2FB36B'), ('ENTREPRISE D', '−2,1 %', '#E5484D')]
    g = f'<g transform="translate({x} {y}) scale({s})"><rect x="-300" y="-150" width="600" height="300" rx="22" fill="#2B2D42"/>'
    for i, (n, v, c) in enumerate(rows):
        yy = -96 + i*64
        g += f'<text x="-260" y="{yy+10}" font-family="F" font-weight="600" font-size="30" fill="#fff" stroke="none">{n}</text><text x="250" y="{yy+10}" text-anchor="end" font-family="F" font-weight="700" font-size="32" fill="{c}" stroke="none">{v}</text>'
    return g + '</g>'
def P_BOURSE(w):
    return _svg(w, '0 0 700 330', screen_ticker(350, 165, 1.0))
def P_PIECES(w):
    inner = (bakery(240, 180, 1.0, cut=True, hl=3)
      + '<path d="M290 110 C420 40 520 60 570 110" stroke-width="5" stroke-dasharray="10 10" fill="none"/>'
      + person(670, 100, .6, '#7FA7E8') + p_label(670, 250, 220, '1 action', '#FFD166', 32)
      + T(670, 304, '= 1 morceau sur 10', 26))
    return _svg(w, '0 0 880 330', inner)
def P_DIVIDENDE(w):
    piles = ''.join(coin(100 + i*76, 260, 1.15) + coin(100 + i*76, 232, 1.15) for i in range(10))
    inner = (p_card(10, 10, 860, 120, '#FFF6E5') + T(440, 62, 'Bénéfice de l’année : 20 000 €', 34) + T(440, 102, 'Emma en garde la moitié et partage 10 000 €', 26, '#6b6b6b')
      + piles + '<rect x="362" y="190" width="80" height="104" rx="12" fill="none" stroke="#E5484D" stroke-width="6"/>'
      + p_label(402, 340, 260, 'ta part : 1 000 €', '#FFD166', 28))
    return _svg(w, '0 0 880 370', inner)
def P_COMPARE(w):
    piece = ('<g transform="translate(660 150) rotate(4)"><rect x="-80" y="-80" width="160" height="160" rx="12" fill="#FFD166"/>'
             + T(0, 14, 'ACTION', 32) + '</g>')
    inner = (p_card(10, 10, 410, 340, '#CDE6FF') + p_card(470, 10, 410, 340, '#FFE0B8')
      + bond_paper(215, 150, 1.4, -4) + piece
      + p_label(215, 300, 300, '5 %, sans risque', '#fff', 28) + p_label(665, 300, 300, 'risquée', '#fff', 28)
      + '<circle cx="445" cy="180" r="34" fill="#121212"/>' + T(445, 192, 'VS', 28, '#fff'))
    return _svg(w, '0 0 890 360', inner)
def ghost_bakery(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})" stroke-dasharray="14 10">'
            '<rect x="-160" y="-130" width="320" height="60" rx="10" fill="#fff"/>'
            '<rect x="-150" y="-70" width="300" height="190" fill="#fff" fill-opacity=".55"/>'
            '<path d="M-170 120 H170" stroke-width="7"/></g>'
            + f'<g transform="translate({x} {y}) scale({s})">' + T(0, -88, '2e boulangerie', 30) + T(0, 60, '?', 110, '#B8B8B8') + '</g>')
def tag(x, y, txt, s=1, rot=-8):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-130 0 L-90 -46 H140 V46 H-90 Z" fill="#FFD166"/>'
            f'<circle cx="-92" cy="0" r="10" fill="#fff"/>' + T(30, 13, txt, 34) + '</g>')
def P_BESOIN(w):
    inner = (p_card(10, 10, 420, 400, '#FFF6E5') + p_card(480, 10, 400, 400, '#F1EAFF')
      + T(220, 60, "aujourd'hui", 32) + T(680, 60, 'son projet', 32)
      + bakery(185, 230, .62) + emma(345, 210, .5)
      + '<path d="M438 210 H458 V190 L476 214 L458 238 V218 H438 Z" fill="#121212"/>'
      + ghost_bakery(680, 230, .66) + tag(690, 360, '100 000 €', .85))
    return _svg(w, '0 0 890 420', inner)
def cloud(x, y, w, h, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M{-w/2+40} {h/2} C{-w/2-30} {h/2} {-w/2-30} {-h/2+40} {-w/2+50} {-h/2+30} '
            f'C{-w/2+70} {-h/2-30} {-40} {-h/2-40} 0 {-h/2+10} C40 {-h/2-50} {w/2-60} {-h/2-30} {w/2-40} {-h/2+30} '
            f'C{w/2+30} {-h/2+40} {w/2+30} {h/2} {w/2-40} {h/2} Z" fill="#fff"/></g>')
def P_BESOIN(w):
    inner = (emma(170, 150, 1.05)
      + '<circle cx="290" cy="150" r="12" fill="#fff"/><circle cx="325" cy="118" r="18" fill="#fff"/>'
      + cloud(600, 170, 440, 300)
      + bakery(600, 175, .62, name='2e boulangerie')
      + tag(620, 330, '100 000 €', .9, -4))
    return _svg(w, '0 0 880 390', inner)
def big_bakery(x, y, s=1):
    awn = ''.join(f'<path d="M{-240+i*48} -70 h48 v26 a24 24 0 0 1 -48 0 Z" fill="{"#FF8FA3" if i%2==0 else "#fff"}" stroke-width="5"/>' for i in range(10))
    return (f'<g transform="translate({x} {y}) scale({s})">{shadow(0, 124, 260, 12)}'
            '<rect x="-250" y="-130" width="500" height="60" rx="10" fill="#fff"/>' + T(0, -88, 'Chez Emma', 36)
            + '<rect x="-240" y="-70" width="480" height="190" fill="#FFF6E5"/>'
            + '<rect x="-210" y="-20" width="130" height="80" rx="6" fill="#CDE6FF" stroke-width="5"/><rect x="80" y="-20" width="130" height="80" rx="6" fill="#CDE6FF" stroke-width="5"/>'
            + '<rect x="-40" y="-20" width="80" height="140" rx="6" fill="#C98F55" stroke-width="5"/>' + awn
            + '<path d="M-260 120 H260" stroke-width="7"/></g>')
def P_BESOIN(w):
    inner = (emma(150, 150, 1.0)
      + '<circle cx="268" cy="150" r="12" fill="#fff"/><circle cx="302" cy="118" r="18" fill="#fff"/>'
      + cloud(600, 170, 480, 300)
      + big_bakery(600, 175, .72)
      + tag(620, 330, '100 000 €', .9, -4))
    return _svg(w, '0 0 880 390', inner)
def cloud2(cx, cy, w, h):
    shapes = [('rect', cx-w/2, cy-h/2+40, w, h-40)]
    circ = [(cx-w/2+70, cy-h/2+60, 70), (cx-w/6, cy-h/2+30, 80), (cx+w/6, cy-h/2+30, 80), (cx+w/2-70, cy-h/2+60, 70)]
    def draw(stroke):
        st = 'stroke="#121212" stroke-width="12"' if stroke else 'stroke="none"'
        g = f'<rect x="{cx-w/2}" y="{cy-h/2+50}" width="{w}" height="{h-50}" rx="60" fill="#fff" {st}/>'
        g += ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" {st}/>' for x, y, r in circ)
        return g
    return draw(True) + draw(False)
def P_BESOIN(w):
    inner = (emma(150, 190, 1.0)
      + '<circle cx="268" cy="190" r="12" fill="#fff"/><circle cx="302" cy="160" r="18" fill="#fff"/>'
      + cloud2(600, 230, 470, 300)
      + big_bakery(600, 240, .68)
      + tag(630, 390, '100 000 €', .9, -4))
    return _svg(w, '0 0 880 450', inner)
def P_BESOIN(w):
    inner = (emma(150, 190, 1.0)
      + '<circle cx="262" cy="196" r="11" fill="#fff" stroke-width="6"/><circle cx="300" cy="170" r="17" fill="#fff" stroke-width="6"/>'
      + '<rect x="345" y="60" width="510" height="330" rx="60" fill="#121212" stroke="none" transform="translate(8 12)"/>'
      + '<rect x="345" y="60" width="510" height="330" rx="60" fill="#fff" stroke-width="6"/>'
      + big_bakery(600, 205, .68)
      + tag(640, 380, '100 000 €', .9, -4))
    return _svg(w, '0 0 880 450', inner)
def suitman(cx, y, sc=1):
    g = person(0, 0, 1, '#2B2D42', '#BBBBBB')
    tie = '<path d="M-22 114 L0 150 L22 114 Z" fill="#fff" stroke-width="4"/><path d="M-8 128 L0 190 L8 128 Z" fill="#E5484D" stroke-width="4"/>'
    return f'<g transform="translate({cx} {y}) scale({sc})">{g}{tie}</g>'
def P_MADOFF(w):
    line = 'M520 290 L600 260 L680 230 L760 200 L840 170'
    inner = (suitman(200, 70, 1.15)
      + p_card(440, 40, 430, 320, '#fff') + T(655, 90, 'ses résultats', 30)
      + f'<path d="M480 310 H840" stroke-width="5"/><path d="{line}" stroke="#2FB36B" stroke-width="10" fill="none"/>'
      + ''.join(f'<circle cx="{520+i*80}" cy="{290-i*30}" r="9" fill="#2FB36B" stroke-width="4"/>' for i in range(5))
      + p_label(655, 132, 300, '+1 % chaque mois', '#BDEFC9', 26))
    return _svg(w, '0 0 880 380', inner)
def investor(x, y, col, name, s=.42):
    return person(x, y, s, col) + T(x, y + 105*s*2.2, name, 26)
def P_PONZI(w):
    a = lambda x1, y1, x2, y2: f'<path d="M{x1} {y1} L{x2} {y2}" stroke-width="7"/>'
    inner = (p_card(320, 110, 240, 170, '#F1EAFF') + T(440, 160, 'MADOFF', 30) + T(440, 200, 'ne place rien', 24, '#6b6b6b')
      + '<rect x="400" y="215" width="80" height="50" rx="8" fill="#C9D2DE"/><circle cx="440" cy="240" r="10" fill="#fff" stroke-width="4"/>'
      + investor(110, 60, '#7FA7E8', 'Marc (ancien)') + investor(770, 60, '#FF9E9E', 'Lucie (nouvelle)')
      + a(700, 170, 580, 190) + '<path d="M590 176 L566 192 L592 204 Z" fill="#121212"/>' + coin(650, 150, .9)
      + a(320, 220, 200, 230) + '<path d="M210 216 L186 232 L212 244 Z" fill="#121212"/>' + coin(260, 260, .9)
      + T(650, 230, '100 €', 26) + T(255, 310, 'ses « intérêts »', 26))
    return _svg(w, '0 0 880 340', inner)
def emptysafe(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">{shadow(0, 110, 120, 12)}<rect x="-110" y="-100" width="220" height="200" rx="16" fill="#8A93A6"/>'
            '<rect x="-90" y="-80" width="180" height="160" rx="10" fill="#2B2D42"/>'
            '<path d="M110 -60 L170 -100 V100 L110 60" fill="#C9D2DE"/>' + T(0, 12, 'VIDE', 40, '#FF6B6B') + '</g>')
def P_CRASH(w):
    ppl = ''.join(person(80 + i*72, 120, .32, ['#7FA7E8', '#FF9E9E', '#7FDDB5', '#FFD166', '#DCD3FF'][i % 5]) for i in range(6))
    inner = (ppl + bubble_s(240, 50, 'je veux récupérer mon argent !') + emptysafe(690, 190, 1.0)
      + '<path d="M500 190 H560" stroke-width="7"/><path d="M552 174 L578 190 L552 206 Z" fill="#121212"/>')
    return _svg(w, '0 0 880 330', inner)
def bubble_s(x, y, txt):
    return f'<rect x="{x-230}" y="{y-34}" width="460" height="62" rx="20" fill="#fff" stroke-width="5"/>' + T(x, y+8, txt, 26)
def P_PONZI(w):
    arr = lambda x1, x2, y: f'<path d="M{x1} {y} H{x2}" stroke-width="7"/><path d="M{x2+10} {y-16} L{x2+34} {y} L{x2+10} {y+16} Z" fill="#121212"/>'
    arl = lambda x1, x2, y: f'<path d="M{x1} {y} H{x2}" stroke-width="7"/><path d="M{x2-10} {y-16} L{x2-34} {y} L{x2-10} {y+16} Z" fill="#121212"/>'
    inner = (person(110, 60, .6, '#FF9E9E') + p_label(110, 250, 180, 'Lucie', '#fff', 28) + T(110, 296, 'nouvelle cliente', 22, '#3d3d3d')
      + p_card(330, 70, 220, 170, '#F1EAFF') + T(440, 120, 'MADOFF', 30) + T(440, 156, 'ne place rien', 22, '#6b6b6b')
      + '<rect x="400" y="174" width="80" height="50" rx="8" fill="#C9D2DE"/><circle cx="440" cy="199" r="10" fill="#fff" stroke-width="4"/>'
      + person(770, 60, .6, '#7FA7E8') + p_label(770, 250, 180, 'Marc', '#fff', 28) + T(770, 296, 'ancien client', 22, '#3d3d3d')
      + arr(200, 290, 150) + coin(250, 110, .8) + T(250, 190, '100 €', 24)
      + arr(570, 650, 150) + coin(610, 110, .8) + T(610, 190, '« intérêts »', 22))
    return _svg(w, '0 0 880 320', inner)
def arrow_r(x1, x2, y, sw=7):
    return f'<path d="M{x1} {y} H{x2}" stroke-width="{sw}"/><path d="M{x2-10} {y-16} L{x2+14} {y} L{x2-10} {y+16} Z" fill="#121212"/>'
def arrow_l(x1, x2, y, sw=7):
    return f'<path d="M{x1} {y} H{x2}" stroke-width="{sw}"/><path d="M{x2+10} {y-16} L{x2-14} {y} L{x2+10} {y+16} Z" fill="#121212"/>'
def oat(x, y, s=1, rot=0, top='OAT', bot='ÉTAT FRANÇAIS', col='#FFFBF0', edge='#D9B26A'):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-80" y="-54" width="160" height="108" rx="8" fill="{col}"/>'
            f'<rect x="-68" y="-42" width="136" height="84" rx="4" stroke="{edge}" stroke-width="3"/>' + T(0, -2, top, 32) + T(0, 30, bot, 16, '#6b6b6b') + '</g>')
def P_BUDGET(w):
    base = 330
    inner = (f'<path d="M80 {base} H800" stroke-width="6"/>'
      + p_card(170, 150, 170, base-150, '#BDEFC9') + T(255, 250, 'impôts', 30) + T(255, 290, 'taxes…', 26, '#3d3d3d')
      + p_card(540, 40, 170, base-40, '#FFC9C9') + T(625, 170, 'écoles', 28) + T(625, 210, 'hôpitaux', 28) + T(625, 250, 'retraites', 28) + T(625, 290, 'armée…', 28)
      + T(255, base+52, 'ce qui rentre', 30) + T(625, base+52, 'ce qui sort', 30)
      + '<path d="M350 40 H520 M350 150 H520" stroke-dasharray="10 10" stroke-width="5"/>'
      + '<path d="M435 52 V138" stroke="#E5484D" stroke-width="7"/><path d="M423 60 L435 46 L447 60 M423 130 L435 144 L447 130" stroke="#E5484D" stroke-width="6"/>'
      + p_label(435, 95, 130, 'déficit', '#fff', 26))
    return _svg(w, '0 0 880 400', inner)
def P_OAT(w):
    grp = (person(700, 40, .42, '#7FA7E8') + person(780, 70, .42, '#FFD166') + person(620, 70, .42, '#7FDDB5'))
    inner = (bank_building(160, 170, .95, 'ÉTAT')
      + arrow_r(290, 540, 130) + oat(410, 66, .75, -4)
      + arrow_l(560, 310, 250) + coin(400, 250, 1) + coin(450, 250, 1)
      + grp + p_label(700, 260, 240, 'les prêteurs', '#fff', 28)
      + T(410, 310, 'de l’argent', 26))
    return _svg(w, '0 0 880 330', inner)
def P_ROLL(w):
    inner = (oat(180, 130, 1, -3, 'OAT', 'empruntée en 2017', '#EDEDED', '#9a9a9a')
      + f'<g transform="translate(180 220) rotate(-6)"><rect x="-120" y="-26" width="240" height="52" rx="10" fill="#FFC9C9" stroke="#E5484D" stroke-width="5"/>' + T(0, 10, 'à rembourser', 28, '#E5484D') + '</g>'
      + oat(700, 130, 1, 3, 'OAT', 'empruntée en 2027')
      + p_label(700, 220, 220, 'nouvel emprunt', '#BDEFC9', 26)
      + arrow_l(600, 300, 130) + coin(420, 90, .9) + coin(480, 90, .9)
      + T(440, 300, 'le nouveau prêt rembourse l’ancien', 30))
    return _svg(w, '0 0 880 330', inner)
def P_FACTURE(w):
    teeth = ''.join(f'L{320+i*30+15} 352 L{320+(i+1)*30} 340 ' for i in range(8))
    inner = (f'<path d="M320 30 H560 V340 {teeth.replace("L560 340 ","")} Z" fill="#fff"/>'.replace(f'L{320+8*30} 340 Z','L560 340 Z')
      + T(440, 80, 'INTÉRÊTS', 32) + T(440, 116, 'janv. → juin 2026', 22, '#6b6b6b')
      + '<path d="M350 140 H530" stroke-dasharray="8 8" stroke-width="4"/>'
      + T(440, 210, '34,5', 64, '#E5484D') + T(440, 252, 'milliards €', 28)
      + '<path d="M350 282 H530" stroke-dasharray="8 8" stroke-width="4"/>' + T(440, 318, 'en 6 mois', 24)
      + ''.join(coin(150 + (i % 2) * 34, 300 - i*30, 1) for i in range(6))
      + ''.join(coin(720 + (i % 2) * 30, 300 - i*30, 1) for i in range(4)))
    return _svg(w, '0 0 880 370', inner)
def P_FACTURE(w):
    zig = ' '.join(f'L{560-i*20-10} 352 L{560-(i+1)*20} 340' for i in range(12))
    inner = (f'<path d="M320 26 H560 V340 {zig} Z" fill="#fff"/>'
      + T(440, 78, 'INTÉRÊTS', 34) + T(440, 114, 'janvier → juin 2026', 22, '#6b6b6b')
      + '<path d="M350 138 H530" stroke-dasharray="8 8" stroke-width="4"/>'
      + T(440, 214, '34,5', 70, '#E5484D') + T(440, 258, 'milliards €', 30)
      + '<path d="M350 284 H530" stroke-dasharray="8 8" stroke-width="4"/>' + T(440, 320, 'en 6 mois', 24)
      + ''.join(coin(170 + (i % 2) * 30, 320 - i*34, 1.1) for i in range(7))
      + ''.join(coin(700 + (i % 2) * 30, 320 - i*34, 1.1) for i in range(5)))
    return _svg(w, '0 0 880 370', inner)
def pan(cx, cy, col):
    return (f'<path d="M{cx-90} {cy} L{cx} {cy-110} L{cx+90} {cy}" stroke-width="4"/>'
            f'<path d="M{cx-110} {cy} H{cx+110} C{cx+100} {cy+50} {cx-100} {cy+50} {cx-110} {cy} Z" fill="{col}"/>')
def mini_tag(x, y, txt, bg, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})"><rect x="-80" y="-22" width="160" height="44" rx="12" fill="{bg}" stroke-width="4"/>' + T(0, 9, txt, 24) + '</g>'
def P_BUDGET(w):
    px, py = 440, 90
    L = (147, 28); R = (733, 152)
    inner = (shadow(440, 382, 140, 12) + f'<path d="M440 {py} V360" stroke-width="10"/><rect x="340" y="356" width="200" height="26" rx="8" fill="#8A93A6"/>'
      + f'<path d="M{L[0]} {L[1]} L{R[0]} {R[1]}" stroke-width="12"/><circle cx="{px}" cy="{py}" r="16" fill="#FFD166"/>'
      + pan(L[0], L[1] + 120, '#BDEFC9') + pan(R[0], R[1] + 120, '#FFC9C9')
      + coin(110, L[1] + 98, 1) + coin(165, L[1] + 98, 1) + coin(138, L[1] + 66, 1)
      + mini_tag(690, R[1] + 4, 'écoles', '#fff', -4) + mini_tag(780, R[1] + 30, 'hôpitaux', '#fff', 5)
      + mini_tag(680, R[1] + 56, 'retraites', '#fff', 3) + mini_tag(780, R[1] + 84, 'routes…', '#fff', -3)
      + p_label(L[0], L[1] + 200, 230, 'ce qui rentre', '#BDEFC9', 28) + T(L[0], L[1] + 250, 'impôts, taxes', 24, '#3d3d3d')
      + p_label(R[0], R[1] + 200, 220, 'ce qui sort', '#FFC9C9', 28)
      + f'<g transform="translate(440 40) rotate(-3)"><rect x="-150" y="-28" width="300" height="56" rx="16" fill="#fff" stroke-width="5"/>' + T(0, 10, 'ça penche !', 30, '#E5484D') + '</g>')
    return _svg(w, '0 0 880 400', inner)
def mini_tag(x, y, txt, bg, rot=0, w=136):
    return f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{-w/2}" y="-19" width="{w}" height="38" rx="10" fill="{bg}" stroke-width="4"/>' + T(0, 8, txt, 21) + '</g>'
def P_BUDGET(w):
    px, py = 440, 70
    L = (147, 8); R = (733, 132)
    pr = R[1] + 150
    inner = (shadow(440, 392, 140, 12) + f'<path d="M440 {py} V370" stroke-width="10"/><rect x="340" y="366" width="200" height="26" rx="8" fill="#8A93A6"/>'
      + f'<path d="M{L[0]} {L[1]} L{R[0]} {R[1]}" stroke-width="12"/><circle cx="{px}" cy="{py}" r="16" fill="#FFD166"/>'
      + pan(L[0], L[1] + 150, '#BDEFC9').replace('-110} ', '-140} ') + pan(R[0], pr, '#FFC9C9').replace(f'L{R[0]} {pr-110}', f'L{R[0]} {R[1]+10}')
      + coin(115, L[1] + 128, 1) + coin(172, L[1] + 128, 1) + coin(143, L[1] + 96, 1)
      + mini_tag(663, pr - 64, 'écoles', '#fff') + mini_tag(803, pr - 64, 'hôpitaux', '#fff')
      + mini_tag(663, pr - 22, 'retraites', '#fff') + mini_tag(803, pr - 22, 'routes…', '#fff')
      + p_label(L[0], L[1] + 230, 230, 'ce qui rentre', '#BDEFC9', 28) + T(L[0], L[1] + 280, 'impôts, taxes', 24, '#3d3d3d')
      + p_label(R[0], pr + 80, 220, 'ce qui sort', '#FFC9C9', 28))
    return _svg(w, '0 0 880 410', inner)
def pan(cx, cy, col, top=None):
    top = cy - 110 if top is None else top
    return (f'<path d="M{cx-90} {cy} L{cx} {top} L{cx+90} {cy}" stroke-width="4"/>'
            f'<path d="M{cx-110} {cy} H{cx+110} C{cx+100} {cy+50} {cx-100} {cy+50} {cx-110} {cy} Z" fill="{col}"/>')
_PB = P_BUDGET
def P_BUDGET(w):
    s = _PB(w)
    return s.replace('<path d="M57 158 L147 48 L237 158"', '<path d="M57 158 L147 18 L237 158"')
