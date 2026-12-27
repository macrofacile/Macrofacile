def arrow(x1, y1, x2, y2, col='#121212', sw=7):
    import math
    a = math.atan2(y2-y1, x2-x1); hx, hy = x2 - 22*math.cos(a), y2 - 22*math.sin(a)
    l = (hx + 14*math.sin(a), hy - 14*math.cos(a)); r = (hx - 14*math.sin(a), hy + 14*math.cos(a))
    return f'<path d="M{x1} {y1} L{hx:.1f} {hy:.1f}" stroke="{col}" stroke-width="{sw}"/><path d="M{x2} {y2} L{l[0]:.1f} {l[1]:.1f} L{r[0]:.1f} {r[1]:.1f} Z" fill="{col}" stroke="{col}" stroke-width="3"/>'
def piggy(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">'
      '<path d="M-118 10 C-150 0 -150 -40 -126 -44" stroke-width="7"/>'
      '<rect x="-80" y="50" width="38" height="60" rx="14" fill="#FF8FAB"/><rect x="40" y="50" width="38" height="60" rx="14" fill="#FF8FAB"/>'
      '<path d="M-120 0 C-120 -70 -60 -100 0 -100 C70 -100 125 -70 125 -10 C125 50 70 80 0 80 C-70 80 -120 60 -120 0 Z" fill="#FFB0C4"/>'
      '<path d="M40 -92 L66 -138 L86 -82" fill="#FF8FAB"/>'
      '<ellipse cx="138" cy="-6" rx="30" ry="36" fill="#FF8FAB"/><ellipse cx="130" cy="-16" rx="5" ry="8" fill="#121212" stroke="none"/><ellipse cx="146" cy="6" rx="5" ry="8" fill="#121212" stroke="none"/>'
      '<circle cx="78" cy="-36" r="9" fill="#121212" stroke="none"/><ellipse cx="80" cy="4" rx="16" ry="9" fill="#FF7A9A" stroke="none"/>'
      '<rect x="-36" y="-108" width="72" height="16" rx="8" fill="#121212" stroke="none"/>'
      '<path d="M-70 -50 C-60 -70 -40 -78 -20 -80" stroke="#fff" stroke-width="10" opacity=".7"/></g>')
def house(x, y, s=1, col='#FFE0B8'):
    return (f'<g transform="translate({x} {y}) scale({s})">{shadow(0, 112, 120, 12)}<rect x="-100" y="-10" width="200" height="120" rx="6" fill="{col}"/>'
            '<path d="M-124 0 L0 -100 L124 0 Z" fill="#FF6B6B"/><rect x="-22" y="40" width="44" height="70" rx="6" fill="#C98B55"/>'
            '<rect x="-80" y="20" width="44" height="40" rx="6" fill="#CDE6FF"/><rect x="36" y="20" width="44" height="40" rx="6" fill="#CDE6FF"/></g>')
def van(x, y, s=1, col='#7FDDB5'):
    return (f'<g transform="translate({x} {y}) scale({s})">{shadow(0, 92, 170, 12)}<rect x="-160" y="-60" width="210" height="130" rx="14" fill="{col}"/>'
            '<path d="M50 -20 H110 L150 20 V70 H50 Z" fill="{col}"/><path d="M62 -8 H104 L132 22 H62 Z" fill="#CDE6FF"/>'
            '<circle cx="-100" cy="74" r="26" fill="#2B2D42"/><circle cx="-100" cy="74" r="10" fill="#C9D2DE"/><circle cx="100" cy="74" r="26" fill="#2B2D42"/><circle cx="100" cy="74" r="10" fill="#C9D2DE"/>'
            + T(-55, 20, 'LIVRAISON', 26) + '</g>').replace('{col}', col)
def factory(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})">{shadow(130, 285, 140, 12)}<rect x="0" y="110" width="260" height="170" rx="10" fill="#fff"/><path d="M0 110 L60 60 V110 L120 60 V110 L180 60 V110" fill="#CDE6FF"/>'
           '<rect x="200" y="10" width="44" height="100" fill="#C9D2DE"/><rect x="30" y="150" width="56" height="48" rx="6" fill="#CDE6FF"/><rect x="120" y="150" width="56" height="48" rx="6" fill="#CDE6FF"/><rect x="190" y="200" width="50" height="80" rx="6" fill="#FFD166"/></g>')
def tag(x, y, txt, bg='#fff', fs=30, rot=0, w=None):
    w = w or (len(txt) * fs * 0.56 + 40)
    return f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{-w/2}" y="-28" width="{w}" height="56" rx="16" fill="{bg}" stroke-width="5"/>' + T(0, fs*0.36, txt, fs) + '</g>'
def stamp(x, y, txt, col='#E5484D', rot=-12, fs=44):
    w = len(txt) * fs * 0.62 + 50
    return f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{-w/2}" y="-38" width="{w}" height="76" rx="12" fill="#fff" stroke="{col}" stroke-width="8"/>' + T(0, fs*0.36, txt, fs, col) + '</g>'
def tie_person(cx, y, sc, shirt):
    return person(cx, y, sc, shirt) + f'<g transform="translate({cx} {y}) scale({sc})"><path d="M-16 112 L0 132 L16 112 Z" fill="#fff" stroke-width="4"/><path d="M-7 126 L0 180 L7 126 Z" fill="#E5484D" stroke-width="4"/></g>'

# ---- Partie 1
def P_TOM(w):
    inner = (p_card(10, 10, 380, 360, '#FFF1DC') + p_card(490, 10, 380, 360, '#E3F7E9')
      + T(200, 60, "aujourd'hui", 34) + T(680, 60, 'dans 2 ans', 34)
      + person(200, 90, .72, '#FFD166') + tag(200, 330, 'stagiaire : 800 €', '#fff', 28)
      + tie_person(680, 90, .72, '#7FA7E8') + tag(680, 330, 'ingénieur : 3 000 €', '#BDEFC9', 28)
      + arrow(412, 190, 478, 190, '#121212', 8))
    return _svg(w, '0 0 890 390', inner)
def P_RICHESSE(w):
    inner = (p_card(10, 20, 340, 300, '#E8F0FF') + p_card(450, 20, 340, 300, '#FFF1DC')
      + arrow(50, 292, 310, 205, '#2FB36B', 8) + ''.join(coin(80 + i*68, 210 - i*24, 1.25) for i in range(4))
      + T(180, 72, 'tes futurs', 32) + T(180, 108, 'salaires', 32)
      + house(545, 215, .58) + piggy(690, 245, .4)
      + T(620, 72, 'ce que tu', 32) + T(620, 108, 'possèdes', 32)
      + '<circle cx="400" cy="170" r="32" fill="#FFD166"/>' + T(400, 186, '+', 48)
      + tag(400, 370, '= ta richesse totale', '#FFD166', 32))
    return _svg(w, '0 0 820 410', inner)
def P_DURABLE(w):
    months = ''.join(coin(240 + i*54, 100, 1.0) for i in range(12))
    inner = (tag(100, 100, '+200 €', '#BDEFC9', 36, 0, 180) + months
      + T(540, 168, 'chaque mois, pour toujours', 34, '#2B6E4A')
      + tag(100, 270, '+1 000 €', '#FFE0B8', 36, 0, 180)
      + coin(270, 270, 1.8) + ''.join(f'<circle cx="{350 + i*54}" cy="270" r="14" fill="#fff" stroke-dasharray="6 6" stroke-width="4"/>' for i in range(10))
      + T(540, 340, 'une seule fois, puis plus rien', 34, '#B5621B'))
    return _svg(w, '0 0 880 370', inner)
def P_IMMO(w):
    inner = (house(200, 200, 1.05)
      + tag(200, 40, '200 000 €', '#fff', 32, -3)
      + arrow(360, 200, 470, 200) + house(650, 200, 1.05, '#FFD9A0')
      + tag(650, 40, '260 000 €', '#BDEFC9', 32, 3)
      + T(650, 360, 'la même maison', 26, '#3d3d3d') + T(200, 360, 'il y a 5 ans', 26, '#3d3d3d'))
    return _svg(w, '0 -10 860 390', inner)
def P_LISSER(w):
    inner = ('<path d="M60 330 H840 M60 330 V30" stroke-width="5"/>'
      + '<path d="M70 200 L170 120 L270 240 L370 90 L470 260 L570 140 L670 230 L780 110" stroke="#E5484D" stroke-width="10"/>'
      + '<path d="M70 190 C250 175 600 175 780 170" stroke="#2FB36B" stroke-width="12"/>'
      + tag(240, 50, 'tes revenus : ça bouge', '#FFC9C9', 28) + tag(560, 290, 'tes dépenses : stables', '#BDEFC9', 28))
    return _svg(w, '0 0 880 360', inner)

# ---- Partie 2
def P_INVESTIR(w):
    inner = (p_card(10, 10, 380, 360, '#FFF1DC') + p_card(490, 10, 380, 360, '#E3F7E9')
      + T(200, 60, "aujourd'hui", 34) + T(680, 60, 'les années suivantes', 32)
      + van(205, 200, .85) + tag(200, 330, 'on paie 50 000 €', '#fff', 28)
      + ''.join(coin(590 + i*58, 220 - (i%2)*40, 1.3) for i in range(4)) + tag(680, 330, 'ça rapporte', '#BDEFC9', 28)
      + arrow(412, 190, 478, 190, '#121212', 8))
    return _svg(w, '0 0 890 390', inner)
def wrench(x, y, s=1):
    return f'<g transform="translate({x} {y}) rotate(-40) scale({s})"><rect x="-10" y="-10" width="20" height="90" rx="8" fill="#C9D2DE"/><path d="M-26 -40 A30 30 0 1 0 26 -40 L12 -18 H-12 Z" fill="#C9D2DE"/></g>'
def P_COUTS(w):
    inner = (p_card(10, 10, 400, 360, '#FFE3E3') + p_card(470, 10, 400, 360, '#E8F0FF')
      + T(210, 60, "1. l'usure", 34) + T(670, 60, "2. les intérêts", 34)
      + van(220, 200, .8, '#C9E9DA') + wrench(330, 130, .8) + tag(210, 330, '−20 % par an', '#fff', 28)
      + bank2(640, 200, .74) + ''.join(coin(810, 260 - i*34, 1) for i in range(3)) + tag(670, 330, 'taux d’intérêt : 2 %', '#fff', 28))
    return _svg(w, '0 0 890 390', inner)
def scale2(left_lab, left_val, right_lab, right_val, tilt, lc, rc):
    import math
    px, py = 440, 80; L = 300; a = math.radians(tilt)
    lx, ly = px - L*math.cos(a), py - L*math.sin(a); rx, ry = px + L*math.cos(a), py + L*math.sin(a)
    def pan(cx, cy, col, lab, val):
        return (f'<path d="M{cx-90} {cy+110} L{cx} {cy+8} L{cx+90} {cy+110}" stroke-width="4"/>'
                f'<path d="M{cx-120} {cy+110} H{cx+120} C{cx+110} {cy+160} {cx-110} {cy+160} {cx-120} {cy+110} Z" fill="{col}"/>'
                + tag(cx, cy + 82, val, '#fff', 40, 0, 190) + T(cx, cy + 210, lab, 38))
    return (shadow(440, 392, 140, 12) + f'<path d="M440 {py} V372" stroke-width="10"/><rect x="340" y="366" width="200" height="26" rx="8" fill="#8A93A6"/>'
            f'<path d="M{lx:.0f} {ly:.0f} L{rx:.0f} {ry:.0f}" stroke-width="12"/><circle cx="{px}" cy="{py}" r="16" fill="#FFD166"/>'
            + pan(lx, ly, lc, left_lab, left_val) + pan(rx, ry, rc, right_lab, right_val))
def P_CALCUL(w):
    return _svg(w, '0 0 880 430', scale2('il coûte', '11 000 €', 'il rapporte', '12 000 €', 8, '#FFC9C9', '#BDEFC9'))
def P_TAUX(w):
    return _svg(w, '0 0 880 430', scale2('il coûte', '12 500 €', 'il rapporte', '12 000 €', -8, '#FFC9C9', '#BDEFC9'))
def P_BANQUE(w):
    bub = lambda x, y, txt, col: f'<rect x="{x-80}" y="{y-36}" width="160" height="64" rx="20" fill="#fff" stroke-width="5"/>' + T(x, y+8, txt, 32, col)
    inner = (bank2(440, 220, 1.05) + T(440, 365, 'la banque', 30)
      + factory(10, 120, .62) + arrow(60, 110, 150, 40, '#2FB36B', 9)
      + factory(700, 120, .62) + arrow(750, 40, 840, 110, '#E5484D', 9)
      + tag(90, 330, 'gagne déjà', '#BDEFC9', 27, 0, 200) + tag(780, 330, 'perd de l’argent', '#FFC9C9', 27, 0, 260)
      + bub(250, 110, 'prêt OK', '#1E8C50') + bub(630, 110, 'refusé', '#E5484D'))
    return _svg(w, '-40 0 960 370', inner)
def P_VOLATIL(w):
    inner = ('<path d="M60 330 H840 M60 330 V30" stroke-width="5"/>'
      + '<path d="M70 170 C250 160 600 165 780 150" stroke="#2FB36B" stroke-width="12"/>'
      + '<path d="M70 180 L170 80 L270 260 L370 60 L470 290 L570 110 L670 250 L780 70" stroke="#E5484D" stroke-width="10"/>'
      + tag(250, 300, 'consommation : stable', '#BDEFC9', 28) + tag(600, 40, 'investissement : ça bouge fort', '#FFC9C9', 28))
    return _svg(w, '0 0 880 360', inner)

# ---- Bonus
def cross(x, y, s=1):
    return f'<path d="M{x-28*s} {y-28*s} L{x+28*s} {y+28*s} M{x+28*s} {y-28*s} L{x-28*s} {y+28*s}" stroke="#E5484D" stroke-width="{10*s}"/>'
def P_MENAGES(w):
    keep = [('loyer', 120), ('courses', 200), ('essence', 280)]
    cut = [('restaurant', 120), ('vacances', 200), ('vêtements', 280)]
    inner = (p_card(10, 10, 400, 340, '#E3F7E9') + p_card(470, 10, 400, 340, '#FFE3E3')
      + T(210, 64, 'on garde', 36) + T(670, 64, 'on coupe', 36)
      + ''.join(tag(210, y, t, '#fff', 30, 0, 240) for t, y in keep)
      + ''.join(tag(650, y, t, '#fff', 30, 0, 240) + cross(800, y, .7) for t, y in cut))
    return _svg(w, '0 0 890 370', inner)
def crane(x, y, s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 V260 M-20 260 H40" stroke-width="10"/><path d="M-60 0 H220" stroke-width="10"/>'
            '<path d="M0 0 L40 -40 L0 -40 Z" fill="#FFD166"/><path d="M180 0 V80" stroke-width="5"/><rect x="160" y="80" width="40" height="30" fill="#FFD166"/>'
            '<path d="M0 30 L30 0 M0 70 L30 40 M0 110 L30 80" stroke-width="5"/></g>')
def P_ENTREPRISES(w):
    inner = (crane(120, 60, .9) + stamp(220, 200, 'ANNULÉ', '#E5484D', -10, 40)
      + factory(560, 30, .7) + stamp(650, 220, 'REPORTÉ', '#E58A1F', 8, 36)
      + tag(200, 360, 'nouveaux chantiers', '#fff', 30) + tag(650, 360, 'achats de machines', '#fff', 30))
    return _svg(w, '0 0 880 400', inner)
def P_RECESSION(w):
    hs = [200, 230, 250, 215, 170]
    bars = ''.join(f'<rect x="{110 + i*140}" y="{330-h}" width="90" height="{h}" rx="10" fill="{"#BDEFC9" if i < 3 else "#FFC9C9"}"/>' for i, h in enumerate(hs))
    inner = ('<path d="M60 330 H840" stroke-width="6"/>' + bars + arrow(520, 60, 760, 140, '#E5484D', 9)
      + T(155, 370, 'T1', 28) + T(295, 370, 'T2', 28) + T(435, 370, 'T3', 28) + T(575, 370, 'T4', 28) + T(715, 370, 'T5', 28)
      + tag(640, 40, '2 trimestres de baisse', '#FFC9C9', 28))
    return _svg(w, '0 0 880 390', inner)
def bank2(x, y, s=1, col='#CDE6FF'):
    cols = ''.join(f'<rect x="{-84+i*50}" y="-8" width="28" height="86" rx="4" fill="#fff"/><rect x="{-90+i*50}" y="-14" width="40" height="12" rx="3" fill="#fff"/>' for i in range(4))
    return (f'<g transform="translate({x} {y}) scale({s})">{shadow(0, 112, 135, 12)}'
            f'<rect x="-104" y="-14" width="208" height="92" fill="{col}" stroke-width="5"/>'
            + cols
            + f'<path d="M-124 -24 L0 -104 L124 -24 Z" fill="#FFD166"/><rect x="-124" y="-30" width="248" height="18" rx="4" fill="#fff"/>'
            + '<circle cx="0" cy="-58" r="22" fill="#fff" stroke-width="5"/>' + T(0, -49, '€', 28)
            + '<rect x="-118" y="78" width="236" height="16" rx="4" fill="#C9D2DE"/><rect x="-134" y="94" width="268" height="16" rx="4" fill="#C9D2DE"/></g>')
_old_couts = P_COUTS
def P_COUTS(w):
    return _old_couts(w)
