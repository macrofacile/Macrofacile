# ---------- illustrations « pro » (v2) ----------
PK = '#121212'; PSK = '#FFE0C2'; PHAIR = '#6B3F24'
def _svg(w, vb, inner):
    return f'<svg width="{w}" viewBox="{vb}" fill="none" stroke="{PK}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">{inner}</svg>'
def shadow(cx, cy, rx, ry=12):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#121212" opacity=".12" stroke="none"/>'
def p_emma(cx, y, sc=1, shirt='#FF8FA3', hat=True, coat=False):
    g = []
    g.append(f'<path d="M-58 30 C-62 -20 -30 -48 0 -48 C30 -48 62 -20 58 30 C60 70 54 96 40 104 L-40 104 C-54 96 -60 70 -58 30 Z" fill="{PHAIR}"/>')
    g.append(f'<path d="M-78 230 C-78 150 -44 124 0 124 C44 124 78 150 78 230 Z" fill="{"#fff" if coat else shirt}"/>')
    if coat:
        g.append('<path d="M0 128 V230 M-22 128 L0 160 L22 128" stroke-width="5"/><rect x="24" y="168" width="26" height="20" rx="4" fill="#CDE6FF" stroke-width="4"/>')
    else:
        g.append('<path d="M-36 136 H36 V230 H-36 Z" fill="#fff" stroke-width="5"/><path d="M-36 140 L-20 126 M36 140 L20 126" stroke-width="5"/><rect x="-18" y="170" width="36" height="22" rx="5" fill="#FFE8B0" stroke-width="4"/>')
    g.append(f'<rect x="-14" y="96" width="28" height="32" fill="{PSK}" stroke-width="5"/>')
    g.append(f'<ellipse cx="0" cy="44" rx="48" ry="54" fill="{PSK}"/>')
    g.append(f'<path d="M-50 34 C-52 -8 -24 -22 0 -22 C26 -22 52 -8 50 34 C40 18 26 10 14 10 C8 20 -4 24 -14 18 C-26 12 -38 20 -50 34 Z" fill="{PHAIR}"/>')
    for x in (-18, 18):
        g.append(f'<ellipse cx="{x}" cy="50" rx="6.5" ry="8.5" fill="{PK}" stroke="none"/><circle cx="{x+2}" cy="47" r="2.4" fill="#fff" stroke="none"/>')
    g.append('<path d="M-30 36 q8 -6 16 -2 M14 34 q8 -4 16 2" stroke-width="4" fill="none"/>')
    g.append('<ellipse cx="-30" cy="68" rx="9" ry="5" fill="#FF8FA3" opacity=".7" stroke="none"/><ellipse cx="30" cy="68" rx="9" ry="5" fill="#FF8FA3" opacity=".7" stroke="none"/>')
    g.append('<path d="M-12 74 q12 12 24 0" stroke-width="5" fill="#fff"/>')
    if hat:
        g.append('<path d="M-40 -18 C-62 -30 -60 -70 -32 -70 C-28 -96 6 -100 14 -80 C34 -96 66 -76 52 -52 C66 -40 56 -18 40 -18 Z" fill="#fff"/><rect x="-40" y="-26" width="80" height="20" rx="6" fill="#fff"/>')
    return f'<g transform="translate({cx} {y}) scale({sc})">{"".join(g)}</g>'
def p_sci(cx, y, sc=1):
    """chercheur : blouse, lunettes, cheveux gris"""
    g = ['<path d="M-78 230 C-78 150 -44 124 0 124 C44 124 78 150 78 230 Z" fill="#fff"/>',
         '<path d="M0 128 V230 M-24 128 L0 162 L24 128" stroke-width="5"/><path d="M-14 128 L0 150 L14 128 Z" fill="#7FA7E8" stroke-width="4"/>',
         '<rect x="24" y="168" width="26" height="20" rx="4" fill="#CDE6FF" stroke-width="4"/>',
         f'<rect x="-14" y="96" width="28" height="32" fill="{PSK}" stroke-width="5"/>',
         f'<ellipse cx="0" cy="46" rx="48" ry="54" fill="{PSK}"/>',
         '<path d="M-52 40 C-64 0 -40 -20 -20 -10 C-14 -30 18 -30 24 -10 C44 -22 66 4 52 40 C46 20 36 12 24 12 C10 22 -10 22 -24 12 C-36 12 -46 22 -52 40 Z" fill="#D9D9D9"/>',
         '<circle cx="-18" cy="52" r="15" fill="#fff" stroke-width="5"/><circle cx="18" cy="52" r="15" fill="#fff" stroke-width="5"/><path d="M-3 52 H3" stroke-width="5"/>',
         f'<circle cx="-18" cy="53" r="5" fill="{PK}" stroke="none"/><circle cx="18" cy="53" r="5" fill="{PK}" stroke="none"/>',
         '<path d="M-12 80 q12 10 24 0" stroke-width="5" fill="none"/>']
    return f'<g transform="translate({cx} {y}) scale({sc})">{"".join(g)}</g>'
def p_baguette(x, y, rot=0, sc=1):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({sc})"><path d="M-70 8 C-80 -4 -70 -18 -50 -18 H50 C70 -18 80 -4 70 8 C62 18 -62 18 -70 8 Z" fill="#E9A04F"/>'
            '<path d="M-44 -6 l14 10 M-14 -8 l14 10 M16 -8 l14 10 M44 -6 l10 8" stroke="#B86B22" stroke-width="5"/><path d="M-50 -12 H40" stroke="#FFD08A" stroke-width="4" opacity=".8"/></g>')
def p_basket(x, y, n, sc=1):
    b = ''.join(p_baguette(-46 + i * (92 / max(1, n - 1) if n > 1 else 0), -22 - (i % 2) * 10, -72 + i * (60 / max(1, n - 1) if n > 1 else 0), .78) for i in range(n))
    return (f'<g transform="translate({x} {y}) scale({sc})">{shadow(0, 76, 86, 12)}{b}<path d="M-90 -10 H90 L74 70 H-74 Z" fill="#D99A5B"/>'
            '<path d="M-84 14 H84 M-80 40 H80" stroke="#A8692F" stroke-width="5"/><path d="M-90 -10 H90" stroke-width="8"/></g>')
def p_mixer(x, y, sc=1):
    gear = ''.join(f'<rect x="-7" y="-46" width="14" height="16" rx="3" fill="#FFD166" stroke-width="4" transform="rotate({a})"/>' for a in range(0, 360, 45))
    return (f'<g transform="translate({x} {y}) scale({sc})">{shadow(0, 172, 100, 12)}'
            '<path d="M-90 150 H90 V170 H-90 Z" fill="#9BB7E0"/>'
            '<path d="M40 150 V20 C40 -20 10 -40 -30 -40 H-80 C-100 -40 -104 -10 -84 -6 H-30 C-10 -6 0 6 0 24 V150 Z" fill="#7FA7E8"/>'
            '<path d="M30 140 V24" stroke="#B9D0F5" stroke-width="6" opacity=".9"/>'
            '<path d="M-70 60 H40 C40 120 20 140 -15 140 C-50 140 -70 120 -70 60 Z" fill="#E8EEF7"/>'
            '<path d="M-40 -6 V40 M-40 40 c-8 6 -8 16 0 20 c8 -4 8 -14 0 -20" stroke-width="5" fill="none"/>'
            f'<g transform="translate(10 -40)">{gear}<circle r="32" fill="#FFD166" stroke-width="5"/><circle r="10" fill="#fff" stroke-width="4"/></g></g>')
def p_label(x, y, w, txt, bg='#fff', fs=30):
    return f'<rect x="{x-w/2}" y="{y-26}" width="{w}" height="52" rx="14" fill="{bg}" stroke-width="5"/>' + T(x, y + fs*0.35, txt, fs)
def p_card(x, y, w, h, bg='#fff'):
    return f'<rect x="{x+8}" y="{y+10}" width="{w}" height="{h}" rx="28" fill="#121212" stroke="none"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="28" fill="{bg}"/>'

# P1-2 : Emma à la main vs avec machine (même heure)
def P_EMMA(w):
    inner = (p_card(10, 10, 410, 380) + p_card(450, 10, 410, 380)
      + T(215, 62, 'à la main', 34) + T(655, 62, 'avec une machine', 34)
      + p_emma(110, 120, .82) + p_basket(300, 250, 3, .95)
      + p_emma(520, 140, .72) + p_mixer(640, 200, .62) + p_basket(780, 250, 6, .8)
      + p_label(215, 350, 230, '10 pains / h', '#FFE0B8') + p_label(655, 350, 230, '30 pains / h', '#BDEFC9'))
    return _svg(w, '0 0 880 410', inner)

# P1-5 : comprendre l'électricité -> inventer l'ampoule
def bulb(cx, cy, s=1, on=True):
    rays = ''.join(f'<path d="M0 -70 V-88" stroke-width="7" transform="rotate({a})"/>' for a in range(-80, 81, 40)) if on else ''
    return (f'<g transform="translate({cx} {cy}) scale({s})">{rays}<path d="M0 -58 a52 52 0 0 0 -31 94 c8 6 9 13 9 20 h44 c0-7 1-14 9-20 a52 52 0 0 0 -31 -94 Z" fill="{"#FFD166" if on else "#fff"}"/>'
            '<path d="M-22 -24 a30 30 0 0 1 16 -18" stroke="#fff" stroke-width="7" opacity=".9"/>'
            '<path d="M-12 40 l12 -24 l12 24" stroke-width="5"/><rect x="-22" y="58" width="44" height="14" rx="4" fill="#CDE6FF"/><rect x="-18" y="72" width="36" height="14" rx="4" fill="#CDE6FF"/><path d="M-8 88 h16" stroke-width="6"/></g>')
def P_ELEC(w):
    inner = (p_card(10, 10, 400, 330, '#EAF3FF') + p_card(470, 10, 400, 330, '#FFF6DC')
      + p_sci(130, 110, .9)
      + '<path d="M300 70 L262 150 H296 L276 220 L340 126 H304 L330 70 Z" fill="#FFD166"/>'
      + harrow(422, 175)
      + bulb(670, 160, 1.25)
      + p_label(210, 300, 330, "comprendre l'électricité", '#fff', 28) + p_label(670, 300, 300, "inventer l'ampoule", '#fff', 28))
    return _svg(w, '0 0 890 360', inner)

# P1-6 : ton invention -> copiée
def p_doc(x, y, rot, stamp=False):
    s = ('<g transform="rotate(-14)"><rect x="-70" y="10" width="140" height="48" rx="10" fill="#fff" stroke="#E5484D" stroke-width="7"/>' + T(0, 46, 'COPIÉ', 34, '#E5484D') + '</g>') if stamp else ''
    return (f'<g transform="translate({x} {y}) rotate({rot})"><rect x="-86" y="-106" width="180" height="220" rx="14" fill="#121212" stroke="none"/><rect x="-90" y="-110" width="180" height="220" rx="14" fill="#fff"/>'
            '<path d="M44 -110 V-80 H90" fill="#EEE" stroke-width="5"/>'
            + bulb(0, -40, .55) + '<path d="M-60 40 H60 M-60 62 H60 M-60 84 H30" stroke-width="5" stroke="#9A9A9A"/>' + s + '</g>')
def P_COPY(w):
    inner = (p_doc(150, 130, -4) + harrow(290, 130) + p_doc(470, 140, 3) + p_doc(560, 136, 9, True)
      + T(150, 286, 'ton invention', 30) + T(520, 296, 'un concurrent la copie', 30))
    return _svg(w, '0 0 700 310', inner)

# P1-7 : brevet
def P_PATENT(w):
    inner = ('<g transform="rotate(-5 200 150)"><rect x="48" y="40" width="300" height="230" rx="16" fill="#121212" stroke="none"/><rect x="40" y="30" width="300" height="230" rx="16" fill="#FFFBF0"/>'
      '<rect x="56" y="46" width="268" height="198" rx="10" stroke="#D9B26A" stroke-width="4"/>'
      + T(190, 92, 'BREVET', 42) + '<path d="M80 124 H300 M80 152 H300 M80 180 H230" stroke="#9A9A9A" stroke-width="5"/>'
      + '<path d="M270 252 l-12 40 l22 -12 l14 20 l4 -42 Z M312 252 l12 40 l-22 -12" fill="#E5484D" stroke-width="5"/>'
      + '<circle cx="290" cy="226" r="42" fill="#FFD166"/><circle cx="290" cy="226" r="30" fill="#FFD166" stroke="#B8860B" stroke-width="4"/>' + T(290, 236, '20 ans', 20) + '</g>')
    return _svg(w, '0 0 420 320', inner)

# P2-2 : maïs
def p_corn(x, y, s=1):
    kern = ''.join(f'<circle cx="{-5 + (i % 2) * 10}" cy="{-120 + (i // 2) * 9}" r="3.4" fill="#F2B705" stroke="none"/>' for i in range(10))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V-96" stroke-width="7"/>'
            '<path d="M0 -24 C-24 -24 -40 -42 -44 -66 C-24 -62 -8 -48 0 -34" fill="#5FCB97"/><path d="M0 -44 C24 -44 40 -62 44 -86 C24 -82 8 -68 0 -54" fill="#7FDDB5"/>'
            f'<ellipse cx="0" cy="-104" rx="14" ry="28" fill="#FFD166"/>{kern}<path d="M-10 -82 C-20 -100 -18 -126 -2 -134 M10 -82 C20 -100 18 -126 2 -134" stroke-width="5" fill="#7FDDB5"/></g>')
def P_CORN(w):
    inner = (p_card(10, 10, 860, 150) + p_card(10, 196, 860, 150)
      + ''.join(p_corn(60 + i * 46, 150, .82) for i in range(4))
      + T(330, 102, 'Iowa', 40) + '<rect x="440" y="62" width="160" height="56" rx="14" fill="#7FDDB5"/>' + T(520, 102, '4 ans', 34)
      + ''.join(p_corn(60 + i * 46, 336, .82) for i in range(2))
      + T(350, 288, 'Alabama', 40) + '<rect x="440" y="248" width="400" height="56" rx="14" fill="#FF9E9E"/>' + T(640, 288, '10 ans', 34))
    return _svg(w, '0 0 890 366', inner)

# P2-6 : grandes inventions
def ico_car():
    return ('<path d="M-46 10 V-2 c0-6 4-10 10-11 l12-3 l14-14 c4-4 9-6 15-6 h22 c8 0 13 3 17 9 l9 12 l12 3 c6 1 9 5 9 11 v9 Z" fill="#FF6B6B"/>'
            '<path d="M-14 -16 l10 -10 h14 v10 Z M16 -26 h8 l8 10 h-16 Z" fill="#CDE6FF" stroke-width="4"/><circle cx="-26" cy="12" r="10" fill="#333"/><circle cx="34" cy="12" r="10" fill="#333"/>')
def ico_plane():
    return ('<path d="M-50 4 C-30 -4 30 -6 46 -2 C54 0 54 6 46 8 C30 12 -30 12 -50 4 Z" fill="#fff"/><path d="M-6 -2 L-24 -34 H-12 L14 -2 M-6 8 L-24 34 H-12 L14 8 M-44 2 L-54 -18 H-46 L-34 0" fill="#7FA7E8" stroke-width="4"/>')
def ico_tv():
    return '<rect x="-40" y="-30" width="80" height="54" rx="8" fill="#5A5F73"/><rect x="-32" y="-22" width="64" height="38" rx="4" fill="#9BE3FF" stroke-width="4"/><path d="M-14 -44 L0 -30 L14 -44 M-20 24 L-26 36 M20 24 L26 36" stroke-width="5"/>'
def ico_fridge():
    return '<rect x="-24" y="-44" width="48" height="88" rx="8" fill="#E8EEF7"/><path d="M-24 -10 H24 M-14 -30 V-20 M-14 4 V20" stroke-width="5"/>'
def ico_pc():
    return '<rect x="-42" y="-36" width="84" height="56" rx="6" fill="#5A5F73"/><rect x="-34" y="-28" width="68" height="40" rx="3" fill="#9BE3FF" stroke-width="4"/><path d="M-12 20 l-4 12 h32 l-4 -12" fill="#CDE6FF" stroke-width="4"/>'
def ico_globe():
    return '<circle r="38" fill="#7FDDB5"/><path d="M-38 0 H38 M0 -38 c-16 20 -16 56 0 76 c16 -20 16 -56 0 -76 M-32 -18 H32 M-32 18 H32" stroke-width="4"/>'
def ico_phone():
    return '<rect x="-22" y="-42" width="44" height="84" rx="9" fill="#2B2D42"/><rect x="-16" y="-34" width="32" height="62" rx="4" fill="#9BE3FF" stroke-width="3"/><path d="M-6 35 H6" stroke="#fff" stroke-width="4"/>'
def ico_bulb():
    return bulb(0, -6, .55)
def pbadge(cx, cy, ico, col):
    return f'<g transform="translate({cx} {cy})"><circle r="54" fill="{col}"/>{ico}</g>'
def P_INV(w):
    inner = (p_card(10, 10, 860, 160) + p_card(10, 200, 860, 160)
      + T(110, 86, '1880', 34) + T(110, 120, '→ 1970', 28)
      + pbadge(270, 90, ico_bulb(), '#FFF1C2') + pbadge(390, 90, ico_car(), '#FFE0E0') + pbadge(510, 90, ico_plane(), '#E3EEFF') + pbadge(630, 90, ico_tv(), '#E0F6EC') + pbadge(750, 90, ico_fridge(), '#EEE9FF')
      + T(110, 276, '1970', 34) + T(110, 310, "→ aujourd'hui", 26)
      + pbadge(330, 280, ico_pc(), '#E3EEFF') + pbadge(510, 280, ico_globe(), '#E0F6EC') + pbadge(690, 280, ico_phone(), '#FFF1C2'))
    return _svg(w, '0 0 890 380', inner)

# BONUS-2 : ordinateurs partout
def p_computer(x, y, rot=0, s=1):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{shadow(0, 96, 80, 10)}'
            '<rect x="-80" y="-80" width="160" height="112" rx="12" fill="#E8EEF7"/><rect x="-66" y="-66" width="132" height="80" rx="6" fill="#3B4A6B" stroke-width="5"/>'
            '<path d="M-52 -50 H10 M-52 -34 H30 M-52 -18 H0" stroke="#9BE3FF" stroke-width="6"/>'
            '<path d="M-14 32 L-20 56 H20 L14 32" fill="#CDE6FF"/><rect x="-70" y="62" width="140" height="22" rx="6" fill="#fff"/><path d="M-56 73 H56" stroke="#BBB" stroke-width="4" stroke-dasharray="6 6"/></g>')
def P_PC(w):
    inner = p_computer(110, 120, -6, .95) + p_computer(270, 100, 2, 1.05) + p_computer(430, 124, 6, .95) + T(270, 290, 'années 90 : des ordinateurs partout', 28)
    return _svg(w, '0 0 540 310', inner)

# BONUS-3 : bureau papier
def P_OFFICE(w):
    inner = ('<rect x="20" y="230" width="820" height="26" rx="8" fill="#C98F55"/><path d="M70 256 V310 M790 256 V310" stroke-width="12"/>'
      + p_computer(150, 140, 0, 1.0)
      + '<g transform="translate(400 150)">' + shadow(0, 80, 90, 10) + '<rect x="-80" y="-10" width="160" height="80" rx="14" fill="#D6DCE6"/><rect x="-60" y="-40" width="120" height="34" rx="6" fill="#fff"/><path d="M-50 30 H50" stroke-width="5"/><circle cx="56" cy="10" r="6" fill="#7FDDB5" stroke-width="3"/>'
      + ''.join(f'<g transform="translate({-30 + i*14} {-70 - i*12}) rotate({-12 + i*9})"><rect x="-40" y="-40" width="80" height="60" rx="4" fill="#fff" stroke-width="4"/><path d="M-28 -24 H24 M-28 -10 H18 M-28 4 H24" stroke="#9A9A9A" stroke-width="4"/></g>' for i in range(3)) + '</g>'
      + ''.join(f'<g transform="translate({580 + i*52} {230})"><rect x="0" y="{-150 if i%2 else -160}" width="44" height="{150 if i%2 else 160}" rx="6" fill="{c}"/><rect x="8" y="{-120 if i%2 else -128}" width="28" height="34" rx="4" fill="#fff" stroke-width="4"/><circle cx="22" cy="-30" r="8" fill="#fff" stroke-width="4"/></g>' for i, c in enumerate(['#FFD166', '#FF9E9E', '#7FDDB5', '#DCD3FF', '#CDE6FF'])))
    return _svg(w, '0 0 860 320', inner)

# BONUS-4 : supermarché
def p_register(x, y, s=1, keypad=True, scanner=False):
    k = ''.join(f'<rect x="{30 + (i % 3) * 22}" y="{-6 + (i // 3) * 20}" width="16" height="14" rx="3" fill="#fff" stroke-width="3"/>' for i in range(9)) if keypad else ''
    sc = ('<g transform="translate(150 -40) rotate(-20)"><path d="M0 0 h56 l10 22 h-46 Z" fill="#FFD166"/><path d="M14 22 l-8 40 h16 l6 -40" fill="#FFD166"/></g>'
          '<path d="M206 -30 L262 -6" stroke="#FF3B3B" stroke-width="5"/>') if scanner else ''
    return (f'<g transform="translate({x} {y}) scale({s})">{shadow(70, 104, 120, 10)}<rect x="-40" y="60" width="240" height="40" rx="8" fill="#B5C2D6"/>'
            '<rect x="-20" y="-20" width="130" height="80" rx="10" fill="#7FA7E8"/><rect x="-10" y="-70" width="70" height="46" rx="6" fill="#3B4A6B"/>'
            '<text x="25" y="-38" text-anchor="middle" font-family="F" font-weight="700" font-size="20" fill="#9BE3FF" stroke="none">2,49 €</text>'
            f'{k}{sc}</g>')
def p_product(x, y):
    bars = ''.join(f'<path d="M{x-28+i*8} {y+4} V{y+30}" stroke-width="{3 if i%2 else 5}"/>' for i in range(8))
    return (f'<rect x="{x-44}" y="{y-60}" width="88" height="100" rx="10" fill="#FF9E9E"/><rect x="{x-36}" y="{y-2}" width="72" height="38" rx="4" fill="#fff" stroke-width="4"/>{bars}')
def P_MARKET(w):
    inner = (p_card(10, 10, 410, 310) + p_card(450, 10, 410, 310)
      + T(215, 58, 'avant', 34) + T(655, 58, 'après', 34)
      + p_register(120, 160, .95)
      + p_register(510, 160, .95, False, True) + p_product(780, 150)
      + T(722, 118, 'BIP !', 28, '#E5484D')
      + p_label(215, 284, 310, 'on tape chaque prix', '#FFC9C9', 28) + p_label(655, 284, 330, 'on scanne le code-barres', '#BDEFC9', 26))
    return _svg(w, '0 0 880 340', inner)
