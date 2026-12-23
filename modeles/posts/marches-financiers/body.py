ICON['oeil'] = '<path d="M4 32 C14 16 50 16 60 32 C50 48 14 48 4 32 Z"/><circle cx="32" cy="32" r="8"/>'
ICON['prix'] = '<path d="M8 32 L30 10 H54 V34 L32 56 Z"/><circle cx="44" cy="20" r="4"/>'
ICON['tirelire'] = '<ellipse cx="30" cy="36" rx="22" ry="16"/><path d="M46 28 L56 24 V36 L50 38"/><path d="M22 52 V58 M38 52 V58 M26 22 H36"/>'
ICON['facial'] = '<rect x="8" y="16" width="48" height="32" rx="5"/><circle cx="32" cy="32" r="8"/>'
ICON['coupon'] = '<circle cx="32" cy="32" r="22"/><path d="M26 22 V42 M26 22 H36 a6 6 0 0 1 0 12 H26"/>'
ICON['horloge'] = '<circle cx="32" cy="32" r="22"/><path d="M32 18 V32 L42 38"/>'
ICON['note'] = '<path d="M32 8 L38 24 L56 24 L42 34 L48 52 L32 42 L16 52 L22 34 L8 24 L26 24 Z"/>'
F = lambda n, t=7: foot('PARTIE 1', n, t)
P['p1'] = [
 cover(1, 'Ça marche comment ?'),
 slide(f'''<div class="tag">Placer ou garder ?</div><div {MID}>
<p class="big" style="font-size:48px">Le taux d'intérêt est à 3 %.<br>Tu as <span class="hl">100 € aujourd'hui</span></p>
{ill(P_CHOIX(880))}
{row('tirelire','Garder ses 100 €','c’est passer à côté des 3 € qu’ils auraient pu rapporter',OP)}
{result('→ 100 € reçus dans 1 an valent donc moins que 100 € aujourd’hui')}</div>''', F(2)),
 slide(f'''<div class="tag">La valeur actuelle</div><div {MID}>
<p class="big" style="font-size:54px">L'argent de demain vaut moins<br><span class="hl">que l'argent d'aujourd'hui</span></p>
{row('horloge','Pourquoi ?','parce qu’aujourd’hui, tu peux le placer et le faire grossir',BP)}
<p class="txt" style="font-size:40px;font-weight:600">Attention, ce n'est pas l'inflation :</p>
{row('prix','Inflation','l’argent perd de la valeur parce que les prix montent',RP)}
{row('tirelire','Valeur actuelle','l’argent futur vaut moins car tu aurais pu le placer',GP)}</div>''', F(3)),
 slide(f'''<div class="tag">Une obligation = un prêt</div><div {MID}>
<p class="big" style="font-size:44px">Tu prêtes à l'État ou à une entreprise,<br><span class="hl">il te rembourse avec des intérêts</span></p>
{ill(P_PRET(820))}
{grid2(tile(None,'Valeur faciale','à la fin','les 100 € qu’on te rend',BP,-1.5),
       tile(None,'Coupon','chaque année','les intérêts versés',OP,1.5),
       tile(None,'Maturité','la durée','2 ans, 10 ans, 30 ans…',VP,1),
       tile(None,'Note','le risque','de AAA (très sûr) à « pourri »',RP,-1))}</div>''', F(4)),
 slide(f'''<div class="tag">Taux ↑ = prix ↓</div><div {MID}>
{ill(P_SEESAW(820))}
{row('coupon','Ton obligation rapporte 3 %','tu l’as achetée 100 €',BP)}
{down('Les nouvelles rapportent 5 %','plus personne ne veut la tienne à 100 €',RP)}
{down('Son prix baisse','jusqu’à rapporter autant que les nouvelles',OP)}
{result('→ et si les taux baissent, son prix monte')}</div>''', F(5)),
 slide(f'''<div class="tag">La courbe des taux</div><div {MID}>
<p class="big" style="font-size:46px">Le taux selon la durée du prêt :<br><span class="hl">ce que le marché prévoit</span></p>
{ill(P_COURBE(880))}
{upr('Normale : les taux longs plus hauts','le marché prévoit une économie en forme',GP)}
{down('Inversée : les taux courts plus hauts','souvent le signe d’une récession à venir',RP)}</div>''', F(6)),
 slide(f'''<div class="tag">À retenir</div><div {MID}>
<p class="big" style="font-size:52px">100 € aujourd'hui<br><span class="hl">valent plus que 100 € demain</span></p>
{row('facial','Une obligation = un prêt','à l’État ou à une entreprise, contre des intérêts',BP)}
{row('down','Quand les taux montent','le prix des obligations baisse',RP)}
{row('oeil','La courbe des taux','montre ce que le marché prévoit',GP)}
{nextpost(2,'Les actions')}</div>''', F(7)),
]
ICON['part'] = '<rect x="8" y="8" width="48" height="48" rx="6"/><path d="M8 32 H56 M32 8 V56"/><rect x="32" y="32" width="24" height="24" fill="#FFD166"/>'
ICON['banque'] = '<path d="M8 24 L32 10 L56 24 Z"/><path d="M14 28 V48 M26 28 V48 M38 28 V48 M50 28 V48"/><path d="M8 54 H56"/>'
ICON['montagne'] = '<path d="M4 54 L22 24 L32 38 L42 18 L60 54 Z"/>'
ICON['main'] = '<path d="M14 34 L28 48 L50 26"/><circle cx="32" cy="32" r="24"/>'
ICON['revendre'] = '<path d="M12 24 H48 M40 14 L50 24 L40 34 M52 42 H16 M24 32 L14 42 L24 52"/>'
F2 = lambda n, t=9: foot('PARTIE 2', n, t)
P['p2'] = [
 cover(2, 'Les actions, c’est quoi ?'),
 slide(f'''<div class="tag">Une entreprise a besoin d'argent</div><div {MID}>
{ill(P_BESOIN(880))}
<p class="big" style="font-size:46px">Emma veut agrandir sa boulangerie.<br>Il lui faut <span class="hl">100 000 €</span></p>
{row('banque','Solution 1 : emprunter','à la banque, ou avec des obligations (Partie 1)',BP)}
{row('part','Solution 2 : vendre des morceaux','de son entreprise : ce sont les actions',OP)}</div>''', F2(2)),
 slide(f'''<div class="tag">Acheter une action</div><div {MID}>
<p class="big" style="font-size:46px">Emma coupe sa boulangerie en 10 morceaux.<br><span class="hl">Tu en achètes 1</span></p>
{ill(P_PIECES(860))}
{row('part','Tu possèdes 10 % de la boulangerie','tu es actionnaire : un petit propriétaire',VP)}
{row('revendre','Tu peux revendre ton morceau','à quelqu’un d’autre, plus tard',GP)}</div>''', F2(3)),
 slide(f'''<div class="tag">Le dividende</div><div {MID}>
<p class="big" style="font-size:46px">Si la boulangerie gagne de l'argent,<br><span class="hl">tu peux en toucher une part</span></p>
{ill(P_DIVIDENDE(860))}
{row('euro','Ta part s’appelle le dividende','1 morceau sur 10 → 1 000 €',OP)}
{down('Mais ce n’est pas garanti','pas de bénéfice ? pas de dividende',RP)}</div>''', F2(4)),
 slide(f'''<div class="tag">Le prix d'une action bouge</div><div {MID}>
<p class="big" style="font-size:46px">Ton morceau vaut ce que les gens<br><span class="hl">sont prêts à payer pour l'avoir</span></p>
{ill(P_OFFRE(880))}
{row('oeil','Ils regardent surtout l’avenir','combien la boulangerie va gagner dans les prochaines années',VP)}</div>''', F2(5)),
 slide(f'''<div class="tag">La bourse</div><div {MID}>
<p class="big" style="font-size:46px">La bourse, c'est le marché<br>où l'on <span class="hl">achète et vend des actions</span></p>
{ill(P_BOURSE(640))}
{row('banque','Seulement les grandes entreprises','les 40 plus grandes de France forment le CAC 40',BP)}
{row('revendre','Les prix changent toute la journée','au rythme des achats et des ventes',GP)}</div>''', F2(6)),
 slide(f'''<div class="tag">Et les taux d'intérêt ?</div><div {MID}>
<p class="big" style="font-size:46px">Actions et obligations<br><span class="hl">se font concurrence</span></p>
{ill(P_COMPARE(820))}
{upr('Les taux montent','les obligations rapportent plus, sans prendre de risque',BP)}
{down('Les actions attirent moins','moins d’acheteurs → leur prix baisse',RP)}
{result('→ quand la BCE monte ses taux, la bourse baisse souvent')}</div>''', F2(7)),
 slide(f'''<div class="tag">Le risque</div><div {MID}>
{ill(P_RISQUE(880))}
<p class="big" style="font-size:46px">Une action peut rapporter beaucoup,<br><span class="hl">ou perdre beaucoup</span></p>
{row('montagne','La prime de risque','en moyenne, sur le long terme, les actions rapportent plus pour compenser ce risque',OP)}
{down('Les chutes peuvent être fortes','le CAC 40 a perdu 42,7 % en 2008',RP)}</div>''', F2(8)),
 slide(f'''<div class="tag">À retenir</div><div {MID}>
<p class="big" style="font-size:50px">Une action,<br><span class="hl">c'est un morceau d'entreprise</span></p>
{row('euro','Elle peut verser un dividende','une part des bénéfices, pas garantie',OP)}
{row('oeil','Son prix dépend de l’avenir','et de ce que les gens sont prêts à payer',VP)}
{row('montagne','Plus de risque que les obligations','ça peut monter fort… ou chuter fort',RP)}
{nextpost('B','L’affaire Madoff')}</div>''', F2(9)),
]
ICON['loupe'] = '<circle cx="28" cy="28" r="16"/><path d="M40 40 L56 56"/>'
ICON['alerte'] = '<path d="M32 8 L58 54 H6 Z"/><path d="M32 26 V38 M32 46 V47"/>'
ICON['prison'] = '<rect x="8" y="10" width="48" height="44" rx="4"/><path d="M20 10 V54 M32 10 V54 M44 10 V54"/>'
ICON['pyramide'] = '<path d="M32 8 L58 54 H6 Z"/><path d="M19 32 H45 M12 44 H52"/>'
FB = lambda n, t=6: foot('BONUS', n, t, bonus=True)
P['bonus'] = [
 cover(0, 'L’affaire Madoff', dark=True),
 slide(f'''<div class="tag">Qui est Bernard Madoff ?</div><div {MID}>
{ill(P_MADOFF(860))}
<p class="big" style="font-size:46px">Un financier très respecté de New York.<br>Ses clients gagnaient <span class="hl">tous les mois</span></p>
{row('oeil','Jamais de mauvaise année','même quand la bourse chutait',GP)}
{row('alerte','Trop beau pour être vrai','on a vu en Partie 2 : pas de gain sans risque',RP)}</div>''', FB(2)),
 slide(f'''<div class="tag">Le système de Ponzi</div><div {MID}>
<p class="big" style="font-size:46px">Il ne plaçait pas l'argent :<br><span class="hl">il payait les anciens avec les nouveaux</span></p>
{ill(P_PONZI(880))}
{row('pyramide','Ça s’appelle une pyramide de Ponzi','du nom d’un escroc des années 1920',VP)}
{down('Pour tenir, il faut toujours plus de nouveaux clients','sinon, il n’y a plus de quoi payer',OP)}</div>''', FB(3)),
 slide(f'''<div class="tag">Pourquoi ça s'écroule</div><div {MID}>
<p class="big" style="font-size:46px">2008 : la crise éclate.<br><span class="hl">Tout le monde veut son argent</span></p>
{ill(P_CRASH(860))}
{down('Mais les caisses sont vides','l’argent n’a jamais été placé',RP)}
{row('loupe','Le 11 décembre 2008','Madoff est arrêté à New York',BP)}</div>''', FB(4)),
 slide(f'''<div class="tag">Le bilan</div><div {MID}>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:26px">
<div style="background:{RP};border:5px solid {K};border-radius:30px;box-shadow:0 9px 0 {K};padding:26px 20px 30px;text-align:center;transform:rotate(-1.5deg)"><div style="font-weight:700;font-size:76px;line-height:1">65 mds $</div><div style="font-size:32px;margin-top:12px">d’argent « fantôme »<br>(estimation)</div></div>
<div style="background:{BP};border:5px solid {K};border-radius:30px;box-shadow:0 9px 0 {K};padding:26px 20px 30px;text-align:center;transform:rotate(1.5deg)"><div style="font-weight:700;font-size:76px;line-height:1">150 ans</div><div style="font-size:32px;margin-top:12px">de prison,<br>la peine maximale</div></div></div>
<p class="big" style="font-size:48px">La plus grande pyramide de Ponzi<br>de l'histoire. <span class="hl">Il est mort en prison en 2021</span></p>
{row('pyramide','Des milliers de victimes','particuliers, banques, associations, partout dans le monde',OP)}</div>''', FB(5)),
 slide(f'''<div class="tag">À retenir</div><div {MID}>
<p class="big" style="font-size:50px">Un gain élevé et sans risque,<br><span class="hl">ça n'existe pas</span></p>
{row('montagne','Rappel de la Partie 2','plus un placement rapporte, plus il est risqué',OP)}
{row('pyramide','Une pyramide de Ponzi','paie les anciens avec l’argent des nouveaux',VP)}
{quizblock}</div>''', FB(6)),
]
P['p2'][-1] = P['p2'][-1].replace('L’affaire Madoff', 'Pourquoi la France emprunte').replace("L'affaire Madoff", 'Pourquoi la France emprunte')
ICON['ecole'] = '<path d="M8 26 L32 12 L56 26 L32 40 Z"/><path d="M18 32 V46 C26 52 38 52 46 46 V32"/>'
ICON['monde'] = '<circle cx="32" cy="32" r="22"/><path d="M10 32 H54 M32 10 C22 22 22 42 32 54 M32 10 C42 22 42 42 32 54"/>'
ICON['boucle'] = '<path d="M14 30 A18 18 0 0 1 48 22"/><path d="M50 10 V24 H36"/><path d="M50 34 A18 18 0 0 1 16 42"/><path d="M14 54 V40 H28"/>'
BIG = lambda num, lab, bg, rot: f'<div style="background:{bg};border:5px solid {K};border-radius:30px;box-shadow:0 9px 0 {K};padding:24px 18px 28px;text-align:center;transform:rotate({rot}deg)"><div style="font-weight:700;font-size:66px;line-height:1">{num}</div><div style="font-size:30px;margin-top:12px">{lab}</div></div>'
P['bonus'] = [
 cover(0, 'Pourquoi la France emprunte ?', dark=True),
 slide(f'''<div class="tag">L’État dépense plus qu’il ne gagne</div><div {MID}>
<p class="big" style="font-size:46px">Chaque année, l’État français<br><span class="hl">dépense plus qu’il ne gagne</span></p>
{ill(P_BUDGET(820))}
{row('ecole','Ses dépenses','écoles, hôpitaux, retraites, routes, armée…',RP)}
{down('Il manque de l’argent : c’est le déficit','106,8 milliards € rien qu’au 1er semestre 2026',OP)}</div>''', FB(2)),
 slide(f'''<div class="tag">Il emprunte avec des obligations</div><div {MID}>
<p class="big" style="font-size:46px">Pour combler le trou, l’État emprunte.<br>Ses obligations s’appellent <span class="hl">des OAT</span></p>
{ill(P_OAT(860))}
{row('coupon','C’est comme en Partie 1','tu prêtes à l’État, il te verse des intérêts puis te rembourse',BP)}
{row('monde','Qui prête ?','banques, assurances, fonds… et plus de la moitié vient de l’étranger',VP)}</div>''', FB(3)),
 slide(f'''<div class="tag">Un record : 340 milliards</div><div {MID}>
<p class="big" style="font-size:46px">En 2027, la France va emprunter<br><span class="hl">340 milliards d’euros</span></p>
{ill(P_ROLL(860))}
{row('boucle','Pourquoi autant ?','une partie sert à rembourser les anciennes OAT qui arrivent à échéance',GP)}
{upr('Plus qu’en 2026','310 milliards cette année : un niveau jamais vu',OP)}</div>''', FB(4)),
 slide(f'''<div class="tag">Emprunter a un prix</div><div {MID}>
<p class="big" style="font-size:46px">Chaque année, l’État paie<br><span class="hl">des intérêts aux prêteurs</span></p>
{ill(P_FACTURE(860))}
{upr('Quand les taux montent','chaque nouvel emprunt coûte plus cher (souviens-toi de la Partie 1)',RP)}
{row('euro','Cet argent ne finance rien d’autre','ni école, ni hôpital : il paie juste le coût de la dette',BP)}</div>''', FB(5)),
 slide(f'''<div class="tag">La dette au total</div><div {MID}>
<p class="big" style="font-size:46px">Toutes ces années d’emprunts<br>s’additionnent : <span class="hl">c’est la dette publique</span></p>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:26px">{BIG('3 631 Md€','fin septembre 2026',RP,-1.5)}{BIG('119,6 %','du PIB (la richesse produite en 1 an)',BP,1.5)}</div>
{row('monde','3e pays le plus endetté de l’UE','derrière la Grèce et l’Italie',VP)}
{row('part','Plus de 50 000 € par habitant','si on partageait la dette entre tous les Français',OP)}</div>''', FB(6)),
 slide(f'''<div class="tag">À retenir</div><div {MID}>
<p class="big" style="font-size:50px">Quand l’État dépense plus qu’il ne gagne,<br><span class="hl">il emprunte avec des OAT</span></p>
{row('boucle','Il réemprunte pour rembourser','les anciennes OAT sont payées avec de nouvelles',GP)}
{upr('Les intérêts coûtent de plus en plus cher','la dette grossit et les taux ont monté',RP)}
{quizblock}</div>''', FB(7)),
]
FB = lambda n, t=7: foot('BONUS', n, t, bonus=True)
P['bonus'] = [P['bonus'][0]] + [s.replace(f'/6</span>', '/7</span>') for s in P['bonus'][1:]]
