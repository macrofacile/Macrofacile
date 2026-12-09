GLOBE = ('<svg width="{w}" viewBox="0 0 300 220" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
 '<circle cx="150" cy="110" r="96" fill="#CDE6FF"/>'
 '<path d="M96 52 c20 6 30 22 22 38 c-8 14 6 26 -4 40 c-8 10 -24 6 -30 -6 c-10 -20 -8 -50 12 -72 Z" fill="#7FDDB5"/>'
 '<path d="M176 40 c26 4 48 24 52 50 c-18 -4 -28 8 -40 4 c-14 -4 -8 -22 -22 -30 c-10 -6 -4 -20 10 -24 Z" fill="#7FDDB5"/>'
 '<path d="M170 132 c18 -6 36 4 34 22 c-2 20 -20 30 -36 24 c-14 -6 -14 -38 2 -46 Z" fill="#7FDDB5"/></svg>')
def people(n, x0, y, col, gap=46):
    return ''.join(f'<circle cx="{x0+i*gap}" cy="{y}" r="14" fill="#FFE0B8" stroke-width="5"/><path d="M{x0+i*gap-20} {y+48} c0-26 40-26 40 0 Z" fill="{col}" stroke-width="5"/>' for i in range(n))
SPLITPIE = ('<svg width="{w}" viewBox="0 0 640 260" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
 '<rect x="20" y="20" width="280" height="110" rx="20" fill="#FFD166"/>' + T(160,72,'Inde',42) + T(160,112,'PIB : énorme',30)
 + '<rect x="340" y="40" width="280" height="90" rx="20" fill="#CDE6FF"/>' + T(480,82,'France',42) + T(480,118,'PIB : un peu moins',28)
 + people(5,70,170,'#FF9E9E') + T(160,252,'1,45 milliard d\'hab.',30)
 + people(1,480,170,'#7FDDB5') + T(480,252,'68 millions',30) + '</svg>')
KOREA = ('<svg width="{w}" viewBox="0 0 640 330" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
 + T(170,34,'1960',38) + T(470,34,'aujourd\'hui',38)
 + '<rect x="60" y="250" width="90" height="16" rx="4" fill="#7FDDB5"/><rect x="190" y="250" width="90" height="16" rx="4" fill="#FFB870"/>'
 + T(105,234,'160 $',30) + T(235,234,'170 $',30)
 + '<rect x="360" y="100" width="90" height="166" rx="8" fill="#7FDDB5"/><rect x="490" y="236" width="90" height="30" rx="6" fill="#FFB870"/>'
 + T(405,88,'33 000 $',32) + T(535,220,'2 400 $',30)
 + '<path d="M20 266 H620"/><path d="M320 50 V290" stroke-dasharray="4 14" stroke-width="5"/>'
 + T(105,306,'Corée',28) + T(235,306,'Ghana',28) + T(405,306,'Corée',28) + T(535,306,'Ghana',28) + '</svg>')
PRICETAGS = ('<svg width="{w}" viewBox="0 0 560 200" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
 '<g transform="rotate(-6 140 100)"><path d="M30 100 L66 56 H250 V144 H66 Z" fill="#FFE0B8"/><circle cx="62" cy="100" r="9" fill="#fff"/>' + T(158,92,'un repas',30) + T(158,130,'Paris : 15 €',32) + '</g>'
 + '<g transform="rotate(5 420 100)"><path d="M310 100 L346 56 H530 V144 H346 Z" fill="#BDEFC9"/><circle cx="342" cy="100" r="9" fill="#fff"/>' + T(438,92,'le même',30) + T(438,130,'Inde : 3 €',32) + '</g></svg>')
WORKER = ('<svg width="{w}" viewBox="0 0 470 230" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
 '<rect x="20" y="40" width="200" height="150" rx="18" fill="#FFB870"/><path d="M20 72 H220"/><rect x="44" y="90" width="152" height="80" rx="12" fill="#FFE0B8"/>'
 '<path d="M80 160 c-6-12 4-18 3-30 c9 8 12 16 7 30 Z M118 160 c-8-15 6-22 3-37 c12 10 15 22 9 37 Z M156 160 c-6-12 4-18 3-30 c9 8 12 16 7 30 Z" fill="#FF6B6B" stroke-width="4"/>'
 + T(120,224,'le capital',28) + T(250,130,'+',60)
 + '<circle cx="370" cy="78" r="34" fill="#FFE0B8"/><path d="M336 70 c0-30 68-30 68 0 Z" fill="#fff"/><path d="M310 190 c0-60 120-60 120 0 Z" fill="#CDE6FF"/>' + T(370,224,'le travail',28) + '</svg>')
def ovens(n, w):
    s = f'<svg width="{w}" viewBox="0 0 {n*86+20} 110" fill="none" stroke="#121212" stroke-width="5" stroke-linejoin="round">'
    for i in range(n):
        x = 10+i*86
        s += f'<rect x="{x}" y="20" width="70" height="72" rx="10" fill="#FFB870"/><rect x="{x+12}" y="42" width="46" height="36" rx="6" fill="#FFE0B8"/>'
    return s + '</svg>'
BROKEN = ('<svg width="{w}" viewBox="0 0 520 200" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
 + ''.join(f'<rect x="{x}" y="60" width="90" height="94" rx="12" fill="#FFB870"/><rect x="{x+15}" y="88" width="60" height="48" rx="8" fill="#FFE0B8"/>' for x in (20,140,260))
 + '<g transform="rotate(14 425 110)"><rect x="380" y="60" width="90" height="94" rx="12" fill="#C9C9C9"/><rect x="395" y="88" width="60" height="48" rx="8" fill="#E8E8E8"/></g>'
 + '<path d="M420 40 l12 18 l-14 8 l12 18" stroke="#FF6B6B" stroke-width="6"/><path d="M380 170 c10-6 20-6 30 0" stroke-width="5"/>'
 + '<path d="M470 30 l10-10 M490 50 l14-4 M478 40 l14-14" stroke="#FF6B6B" stroke-width="5"/></svg>')
CEILING = ('<svg width="{w}" viewBox="0 0 560 240" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
 '<path d="M30 210 H540 M30 210 V20"/><path d="M30 200 C120 120 200 70 300 56 C380 46 450 44 530 44" stroke="#7FDDB5" stroke-width="10"/>'
 '<path d="M30 40 H540" stroke="#FF6B6B" stroke-width="5" stroke-dasharray="14 12"/>' + T(430,30,'le plafond',32,'#FF6B6B')
 + T(300,238,'nombre de fours →',30) + '</svg>')
ROCKET = ('<svg width="{w}" viewBox="0 0 560 240" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
 '<path d="M30 210 H540 M30 210 V20"/><path d="M30 200 C120 140 200 110 280 104 C340 100 380 100 420 96" stroke="#C9C9C9" stroke-width="8"/>'
 '<path d="M30 200 C120 140 200 110 280 100 C360 88 440 60 530 16" stroke="#7FDDB5" stroke-width="10"/><path d="M506 16 L532 14 L524 40" stroke="#7FDDB5" stroke-width="10"/>'
 + T(470,132,'sans progrès',30,'#8A8A8A') + T(330,56,'avec progrès',32) + '</svg>')
BOOK = ('<svg width="{w}" viewBox="0 0 300 200" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
 '<path d="M150 50 C120 30 70 30 30 40 V170 C70 160 120 160 150 180 C180 160 230 160 270 170 V40 C230 30 180 30 150 50 Z" fill="#fff"/><path d="M150 50 V180"/>'
 '<path d="M60 70 H120 M60 96 H120 M60 122 H110 M180 70 H240 M180 96 H240 M180 122 H230" stroke-width="5"/>'
 '<circle cx="240" cy="40" r="26" fill="#FFD166"/><path d="M240 26 V54 M226 40 H254" stroke-width="5"/></svg>')

WAITER = ('<svg width="{w}" viewBox="0 0 520 220" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
 '<circle cx="110" cy="70" r="36" fill="#FFE0B8"/><path d="M50 200 c0-70 120-70 120 0 Z" fill="#fff"/><path d="M100 140 l10 14 l10 -14" stroke-width="5"/>'
 '<path d="M180 120 H260" stroke-width="5"/><ellipse cx="220" cy="112" rx="44" ry="10" fill="#E0E0E0"/><path d="M190 110 c0-30 60-30 60 0" fill="#FFB870"/>'
 + harrow(290,120) + '<rect x="350" y="64" width="160" height="112" rx="16" fill="#7FDDB5"/>' + T(430,112,'salaire',32) + T(430,152,'plus bas',34) + '</svg>')

# ---------- PARTIE 1 ----------
F = lambda n, t=7: foot('PARTIE 1', n, t)
P['p1'] = [
 cover(1, 'Pourquoi certains pays<br>sont plus riches ?').replace('white-space:nowrap">Pourquoi','white-space:normal;text-align:center">Pourquoi'),
 slide(f'''<div class="tag">Comment on compare ?</div><div class="mid" style="gap:51px;margin:auto 0">
{ill(SPLITPIE.format(w=784),0,0)}
<p class="big" style="font-size:48px">L'Inde produit plus que la France…<br><span class="hl">mais elle a 20 fois plus d'habitants</span></p>
{row('menage',"On divise par le nombre d'habitants","c'est le PIB par habitant",GP)}
{result('→ Inde ≈ 2 700 $ · France ≈ 46 000 $')}</div>''', F(2)),
 slide(f'''<div class="tag">Attention aux prix</div><div class="mid" style="gap:68px;margin:auto 0">
{ill(PRICETAGS.format(w=860),0,0)}
<p class="big" style="font-size:50px">Avec 100 $, tu n'achètes<br><span class="hl">pas la même chose partout</span></p>
{row('pourcent','On corrige avec les prix de chaque pays','pour comparer ce que les gens peuvent vraiment acheter',OP)}</div>''', F(3)),
 slide(f'''<div class="tag">Pourquoi moins cher là-bas ?</div><div class="mid" style="gap:34px;margin:auto 0">
{ill(WAITER.format(w=582),0,0)}
{row('menage','Les salaires sont plus bas','un serveur gagne beaucoup moins qu\'à Paris'.replace(chr(92),'') if False else "un serveur gagne beaucoup moins qu'à Paris",BP)}<div class="arrow">↓</div>
{row('euro','Donc les repas, le coiffeur, le taxi…','coûtent moins cher à produire, et à acheter',GP)}
{okrow('Sauf ce qui vient du monde entier','iPhone, essence : même prix partout',RP,'no')}</div>''', F(4)),
 slide(f'''<div class="tag">Le grand rattrapage</div><div class="mid" style="gap:51px;margin:auto 0">
{ill(KOREA.format(w=784),0,0)}
<p class="big" style="font-size:48px">En 1960, la Corée du Sud<br>était <span class="hl">aussi pauvre que le Ghana</span></p>
{result("→ aujourd'hui, elle est 14 fois plus riche")}</div>''', F(5)),
 slide(f'''<div class="tag">Mais pas partout</div><div class="mid" style="gap:51px;margin:auto 0">
{ill(GLOBE.format(w=400),0,0)}
{okrow("Les pays d'Asie ont rattrapé","Corée du Sud, Taïwan, Singapour…",GP,'ok')}
{okrow("Beaucoup de pays d'Afrique non","ils sont restés pauvres, avec peu de croissance",RP,'no')}
{result("→ le rattrapage n'est pas automatique")}</div>''', F(6)),
 slide(f'''<div class="tag">À retenir</div><div class="mid" style="gap:40px;margin:auto 0">
{ill(GLOBE.format(w=260),0,0)}
<p class="big" style="font-size:52px">Pour comparer des pays :<br><span class="hl">le PIB par habitant</span></p>
{row('euro','Corrigé des prix de chaque pays',"pour comparer ce qu'on peut vraiment acheter",OP)}
{row('monde','Certains pays rattrapent les riches','mais pas tous',BP)}
{nextpost(2,"D'où vient la croissance ?")}</div>''', F(7)),
]

BAKERS = ('<svg width="{w}" viewBox="0 0 760 210" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
 + ''.join(f'<circle cx="{x}" cy="60" r="26" fill="#FFE0B8"/><path d="M{x-26} 54 c0-26 52-26 52 0 Z" fill="#fff"/><path d="M{x-42} 160 c0-56 84-56 84 0 Z" fill="#CDE6FF"/>' for x in (60,160))
 + ''.join(f'<rect x="{x}" y="50" width="110" height="110" rx="14" fill="#FFB870"/><rect x="{x+18}" y="84" width="74" height="56" rx="8" fill="#FFE0B8"/>' + T(x+55,200,lab,34,col) for x,lab,col in ((270,'+100','#121212'),(420,'+60','#121212'),(570,'+10','#FF6B6B')))
 + '</svg>')

# ---------- PARTIE 2 ----------
F = lambda n, t=7: foot('PARTIE 2', n, t)
P['p2'] = [
 cover(2, "D'où vient la croissance ?"),
 slide(f'''<div class="tag">Pour produire, il faut…</div><div class="mid" style="gap:61px;margin:auto 0">
{ill(WORKER.format(w=560),0,0)}
{row('usine','Du capital',"les machines, les bâtiments : les fours d'Emma",OP)}
{row('menage','Du travail','les gens qui travaillent : les boulangers',BP)}
{result('→ plus de fours, plus de baguettes')}</div>''', F(2)),
 slide(f'''<div class="tag">Le 1er four change tout</div><div class="mid" style="gap:24px;margin:auto 0">
{ill(BAKERS.format(w=700),0,0)}
<p class="big" style="font-size:48px">Emma n'a que <span class="hl">2 boulangers</span></p>
{upr('1er four : +100 baguettes','les 2 boulangers l\'utilisent à fond'.replace(chr(92),'') if False else "les 2 boulangers l'utilisent à fond",GP).replace('#FF6B6B','#7FDDB5')}
{upr('2e four : +60 baguettes','ils se partagent les 2 fours, ils courent partout',BP).replace('#FF6B6B','#7FDDB5')}
{upr('3e four : +10 baguettes',"plus personne n'a le temps de s'en occuper",OP).replace('#FF6B6B','#7FDDB5')}
{result('→ chaque four en plus sert moins')}</div>''', F(3)),
 slide(f'''<div class="tag">Et les fours s'usent</div><div class="mid" style="gap:57px;margin:auto 0">
{ill(BROKEN.format(w=780),0,0)}
<p class="big" style="font-size:50px">Chaque année,<br><span class="hl">des fours tombent en panne</span></p>
{row('cle','Emma a 20 fours, 2 cassent par an','elle doit en racheter 2… juste pour garder la même production',OP)}</div>''', F(4)),
 slide(f'''<div class="tag">Le plafond</div><div class="mid" style="gap:57px;margin:auto 0">
{ill(CEILING.format(w=800),0,0)}
<p class="big" style="font-size:48px">Un jour, tout l'argent d'Emma sert<br><span class="hl">à remplacer les fours cassés</span></p>
{result('→ la boulangerie ne grandit plus')}
<p class="txt" style="font-size:36px">Pour un pays, c'est pareil.</p></div>''', F(5)),
 slide(f'''<div class="tag">La vraie clé : le progrès</div><div class="mid" style="gap:51px;margin:auto 0">
{ill(ROCKET.format(w=716),0,0)}
{upr('Un four 2 fois plus rapide','avec les mêmes boulangers',GP).replace('#FF6B6B','#7FDDB5')}
{upr('Une meilleure organisation','moins de temps perdu',BP).replace('#FF6B6B','#7FDDB5')}
{result('→ plus de baguettes, sans plafond')}</div>''', F(6)),
 slide(f'''<div class="tag">À retenir</div><div class="mid" style="gap:36px;margin:auto 0">
{ill(ROCKET.format(w=480),0,0)}
<p class="big" style="font-size:50px">Accumuler des machines<br><span class="hl">finit par plafonner</span></p>
{row('usine','Plus de capital','une croissance qui ralentit',OP)}
{row('up','Le progrès technique','une croissance qui peut durer',GP)}
{nextpost('B','Pourquoi la France grandit lentement ?').replace('Partie B/2','Bonus')}</div>''', F(7)),
]


# ---------- BONUS ----------
GROW = ('<svg width="{w}" viewBox="0 0 560 300" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
 + ''.join(f'<rect x="{x}" y="{250-h}" width="120" height="{h}" rx="10" fill="{c}"/>' + T(x+60,238-h,v,34) + T(x+60,290,n,30) for x,h,c,v,n in ((40,30,'#CDE6FF','≈ 1 %','France'),(220,130,'#FFB870','≈ 5 %','Chine'),(400,180,'#7FDDB5','≈ 7 %','Inde')))
 + '<path d="M20 250 H540"/></svg>')
DOTS = ('<svg width="{w}" viewBox="0 0 560 250" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
 '<path d="M30 220 H540 M30 220 V20"/><path d="M30 210 C120 130 200 80 300 66 C380 56 450 54 530 54" stroke="#7FDDB5" stroke-width="10"/>'
 '<path d="M30 46 H540" stroke="#FF6B6B" stroke-width="5" stroke-dasharray="14 12"/>'
 '<circle cx="90" cy="160" r="18" fill="#7FDDB5"/><circle cx="470" cy="56" r="18" fill="#CDE6FF"/>'
 + T(130,200,'Inde',30) + T(470,110,'France',30) + T(430,34,'le plafond',26,'#FF6B6B') + '</svg>')
COPY = ('<svg width="{w}" viewBox="0 0 560 210" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
 '<rect x="40" y="40" width="150" height="130" rx="18" fill="#FFB870"/><rect x="64" y="76" width="102" height="72" rx="10" fill="#FFE0B8"/>' + T(115,200,'inventé',28)
 + harrow(230,105) + '<rect x="330" y="40" width="150" height="130" rx="18" fill="#FFB870"/><rect x="354" y="76" width="102" height="72" rx="10" fill="#FFE0B8"/>' + T(405,200,'copié',28)
 + '<circle cx="500" cy="44" r="30" fill="#7FDDB5"/><path d="M486 44 l10 10 l18 -20" stroke-width="5"/></svg>')
BULB = ('<svg width="{w}" viewBox="0 0 300 230" fill="none" stroke="#121212" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">'
 '<path d="M150 30 C100 30 74 70 80 106 C84 132 106 146 112 170 H188 C194 146 216 132 220 106 C226 70 200 30 150 30 Z" fill="#FFD166"/>'
 '<path d="M116 190 H184 M124 210 H176" /><path d="M126 140 L138 100 L150 128 L162 100 L174 140" stroke-width="5"/>'
 '<path d="M50 50 l-20 -14 M250 50 l20 -14 M40 110 h-24 M260 110 h24" stroke="#FFD166" stroke-width="8"/></svg>')
F = lambda n, t=6: foot('', n, t, bonus=True)
P['bonus'] = [
 cover(0, 'Pourquoi la France<br>grandit lentement ?', dark=True).replace('white-space:nowrap">Pourquoi','white-space:normal;text-align:center">Pourquoi'),
 slide(f'''<div class="tag">Le constat</div><div class="mid" style="gap:50px;margin:auto 0">
{ill(GROW.format(w=640),0,0)}
<p class="big" style="font-size:50px">Ces dernières années,<br>la France grandit <span class="hl">d'environ 1 % par an</span></p>
{row('monde',"L'Inde et la Chine vont bien plus vite","5 à 7 fois plus vite",OP)}</div>''', F(2)),
 slide(f'''<div class="tag">Rappel : le plafond</div><div class="mid" style="gap:50px;margin:auto 0">
{ill(DOTS.format(w=720),0,0)}
<p class="big" style="font-size:48px">La France a déjà<br><span class="hl">beaucoup de « fours »</span></p>
{row('usine','Usines, routes, ordinateurs…','chaque machine en plus rapporte peu',BP)}</div>''', F(3)),
 slide(f'''<div class="tag">Les pays pauvres rattrapent vite</div><div class="mid" style="gap:44px;margin:auto 0">
{ill(COPY.format(w=680),0,0)}
{row('cle',"Ils ont peu de machines","chaque machine en plus rapporte beaucoup",GP)}
{row('etoile',"Ils copient ce qui existe déjà","pas besoin de tout inventer",OP)}
{result('→ rattraper, ça va vite')}</div>''', F(4)),
 slide(f'''<div class="tag">Pour la France : le progrès</div><div class="mid" style="gap:44px;margin:auto 0">
{ill(BULB.format(w=380),0,0)}
<p class="big" style="font-size:48px">Pour grandir, il faut<br><span class="hl">inventer du nouveau</span></p>
{row('up',"Inventer, c'est plus lent que copier",'nouvelles machines, nouvelles idées, IA…',BP)}</div>''', F(5)),
 slide(f'''<div class="tag">À retenir</div><div class="mid" style="gap:36px;margin:auto 0">
{ill(GROW.format(w=420),0,0)}
<p class="big" style="font-size:50px">Un pays riche grandit<br><span class="hl">moins vite qu'un pays pauvre</span></p>
{row('etat','Les pays pauvres rattrapent','ils copient → ça va vite',GP)}
{row('up','Les pays riches inventent','ça prend plus de temps',BP)}
{quizblock}</div>''', F(6)),
]
