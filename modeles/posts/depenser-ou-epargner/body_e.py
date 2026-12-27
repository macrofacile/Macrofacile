exec(open('icons.py').read())
ICON['maison'] = '<path d="M8 30 L32 10 L56 30"/><path d="M14 26 V54 H50 V26"/><path d="M28 54 V40 H36 V54"/>'
ICON['calend'] = '<rect x="10" y="14" width="44" height="40" rx="6"/><path d="M10 26 H54 M22 8 V18 M42 8 V18"/>'
ICON['cadeau'] = '<rect x="10" y="26" width="44" height="28" rx="4"/><path d="M6 18 H58 V26 H6 Z M32 18 V54"/><path d="M32 18 C24 4 12 10 20 18 M32 18 C40 4 52 10 44 18"/>'
ICON['usine'] = '<path d="M8 54 V30 L22 20 V30 L36 20 V30 L50 20 V54 Z"/><path d="M44 20 V8 H52 V20"/>'
ICON['cle'] = '<circle cx="22" cy="22" r="12"/><path d="M30 30 L54 54 M44 44 L50 38 M50 50 L56 44"/>'
ICON['graph'] = '<path d="M8 54 H56"/><path d="M12 44 L24 30 L34 38 L52 16"/><path d="M42 16 H52 V26"/>'
ICON['caddie'] = '<path d="M6 12 H14 L22 42 H50 L56 20 H17"/><circle cx="26" cy="52" r="4"/><circle cx="46" cy="52" r="4"/>'
ICON['grue'] = '<path d="M20 56 V10 M6 10 H56 M50 10 V28"/><rect x="44" y="28" width="12" height="10"/>'
F1 = lambda n, t=7: foot('PARTIE 1', n, t)
F2 = lambda n, t=7: foot('PARTIE 2', n, t)
FB = lambda n, t=6: foot('BONUS', n, t, bonus=True)
P['p1'] = [
 cover(1, 'Pourquoi on dépense ?'),
 slide(f'''<div class="tag">Pas seulement le salaire du mois</div><div {MID}>
<p class="big" style="font-size:46px">Tom est stagiaire : il gagne 800 € par mois.<br><span class="hl">Mais il sait qu'il gagnera bien plus</span></p>
{ill(P_TOM(880))}
{row('cle','Il achète quand même une voiture','à crédit, car il compte sur ses futurs salaires',BP)}
{result('→ on dépense selon ce qu’on gagnera, pas seulement selon ce qu’on gagne')}</div>''', F1(2)),
 slide(f'''<div class="tag">Ta richesse totale</div><div {MID}>
<p class="big" style="font-size:46px">Pour décider de dépenser,<br>on regarde <span class="hl">2 choses</span></p>
{ill(P_RICHESSE(820))}
{row('calend','Tes futurs salaires','tout ce que tu vas gagner en travaillant',BP)}
{row('maison','Ce que tu possèdes déjà','ton épargne, ton logement, un héritage…',OP)}</div>''', F1(3)),
 slide(f'''<div class="tag">Durable ou une seule fois ?</div><div {MID}>
<p class="big" style="font-size:46px">Une hausse durable ou un coup de pouce,<br><span class="hl">ce n'est pas pareil</span></p>
{ill(P_DURABLE(880))}
{upr('Augmentation de 200 € par mois','elle dure : on dépense nettement plus',GP)}
{row('cadeau','Prime de 1 000 € une seule fois','on dépense un peu, on épargne le reste',OP)}</div>''', F1(4)),
 slide(f'''<div class="tag">Ce que tu possèdes compte aussi</div><div {MID}>
<p class="big" style="font-size:46px">Ta maison prend de la valeur :<br><span class="hl">tu te sens plus riche</span></p>
{ill(P_IMMO(820))}
{upr('Les prix de l’immobilier montent','les propriétaires dépensent plus',GP)}
{down('Les prix baissent','ils se serrent la ceinture',RP)}
{result('→ c’est l’effet richesse')}</div>''', F1(5)),
 slide(f'''<div class="tag">On lisse ses dépenses</div><div {MID}>
<p class="big" style="font-size:46px">Tes revenus bougent,<br><span class="hl">tes dépenses beaucoup moins</span></p>
{ill(P_LISSER(860))}
{row('tirelire','Un mois difficile ?','on puise un peu dans son épargne',BP)}
{row('caddie','Un bon mois ?','on met de côté plutôt que de tout dépenser',GP)}</div>''', F1(6)),
 slide(f'''<div class="tag">À retenir</div><div {MID}>
<p class="big" style="font-size:52px">On dépense selon<br><span class="hl">sa richesse totale</span></p>
{row('calend','Futurs salaires + ce qu’on possède','pas seulement le salaire du mois',BP)}
{row('cadeau','Une hausse durable change nos dépenses','une prime ponctuelle, beaucoup moins',OP)}
{row('maison','Quand nos biens prennent de la valeur','on dépense plus : l’effet richesse',GP)}
{nextpost(2, 'Pourquoi les entreprises investissent')}</div>''', F1(7)),
]
P['p2'] = [
 cover(2, 'Pourquoi les entreprises investissent ?'),
 slide(f'''<div class="tag">Investir, c'est quoi ?</div><div {MID}>
<p class="big" style="font-size:46px">Une entreprise investit quand elle achète<br><span class="hl">de quoi produire plus demain</span></p>
{ill(P_INVESTIR(880))}
{row('usine','Machines, camions, usines, ordinateurs','on paie tout de suite, ça rapporte pendant des années',BP)}
{result('→ la question : est-ce que ça rapportera plus que ça coûte ?')}</div>''', F2(2)),
 slide(f'''<div class="tag">Les 2 coûts cachés</div><div {MID}>
<p class="big" style="font-size:46px">Un camion de livraison à 50 000 €<br><span class="hl">coûte aussi chaque année</span></p>
{ill(P_COUTS(640))}
{down('Il s’use','il dure environ 5 ans : il perd 10 000 € de valeur par an',RP)}
{row('banque','Le taux d’intérêt est à 2 %','emprunter 50 000 € coûte 1 000 € d’intérêts par an',BP)}
{row('tirelire','Sans emprunter, ça coûte pareil','placé à la banque, cet argent aurait rapporté 1 000 €',GP)}</div>''', F2(3)),
 slide(f'''<div class="tag">Ça vaut le coup ?</div><div {MID}>
<p class="big" style="font-size:46px">Le camion coûte 11 000 € par an<br>et en <span class="hl">rapporte 12 000</span></p>
{ill(P_CALCUL(820))}
{upr('Il rapporte plus qu’il ne coûte','l’entreprise l’achète',GP)}
{result('→ 10 000 € d’usure + 1 000 € d’intérêts = 11 000 € par an')}</div>''', F2(4)),
 slide(f'''<div class="tag">Et si les taux montent ?</div><div {MID}>
<p class="big" style="font-size:46px">Le taux d'intérêt passe de 2 % à 5 % :<br><span class="hl">le camion coûte 12 500 € par an</span></p>
{ill(P_TAUX(740))}
{down('Il coûte plus qu’il ne rapporte','l’entreprise renonce : quand les taux montent, on investit moins',RP)}
{upr('C’est déjà arrivé','entre 2021 et 2023, les taux des crédits aux entreprises ont pris environ 3 points',OP)}</div>''', F2(5)),
 slide(f'''<div class="tag">Les profits d'aujourd'hui comptent</div><div {MID}>
<p class="big" style="font-size:46px">Pour investir, il faut de l'argent,<br><span class="hl">et les banques préfèrent les bons élèves</span></p>
{ill(P_BANQUE(860))}
{row('euro','L’entreprise qui gagne déjà de l’argent','peut payer elle-même ou emprunter facilement',GP)}
{down('Celle qui perd de l’argent','a du mal à emprunter, même avec de bonnes idées',RP)}</div>''', F2(6)),
 slide(f'''<div class="tag">À retenir</div><div {MID}>
<p class="big" style="font-size:52px">Une entreprise investit si ça<br><span class="hl">rapporte plus que ça coûte</span></p>
{row('cle','Le coût d’une machine','son usure + les intérêts qu’on aurait pu toucher',BP)}
{upr('Taux plus hauts','moins d’investissement',RP)}
{row('graph','L’investissement dépend de l’avenir','si les ventes s’annoncent mauvaises, le projet est annulé',OP)}
{nextpost('B', 'Que se passe-t-il en récession ?')}</div>''', F2(7)),
]
BIG = lambda num, lab, bg, rot: f'<div style="background:{bg};border:5px solid {K};border-radius:30px;box-shadow:0 9px 0 {K};padding:24px 18px 28px;text-align:center;transform:rotate({rot}deg)"><div style="font-weight:700;font-size:70px;line-height:1">{num}</div><div style="font-size:30px;margin-top:12px">{lab}</div></div>'
P['bonus'] = [
 cover(0, 'Que se passe-t-il en récession ?', dark=True),
 slide(f'''<div class="tag">Une récession, c'est quoi ?</div><div {MID}>
<p class="big" style="font-size:46px">Quand le pays produit moins<br><span class="hl">plusieurs mois de suite</span></p>
{ill(P_RECESSION(860))}
{down('Le PIB baisse 2 trimestres d’affilée','c’est la définition la plus courante',RP)}
{row('graph','Mais tout ne baisse pas pareil','les ménages et les entreprises réagissent différemment',BP)}</div>''', FB(2)),
 slide(f'''<div class="tag">Les ménages : on fait attention</div><div {MID}>
<p class="big" style="font-size:46px">On garde l'essentiel,<br><span class="hl">on coupe le reste</span></p>
{ill(P_MENAGES(880))}
{row('tirelire','On puise un peu dans son épargne','pour garder son niveau de vie',BP)}
{result('→ la consommation baisse peu, et lentement')}</div>''', FB(3)),
 slide(f'''<div class="tag">Les entreprises : on freine tout</div><div {MID}>
<p class="big" style="font-size:46px">Les ventes s'annoncent mauvaises :<br><span class="hl">les projets s'arrêtent net</span></p>
{ill(P_ENTREPRISES(720))}
{row('grue','Nouveaux projets annulés','nouvelle usine, nouveau magasin : tout est mis en pause',OP)}
{down('Embauches gelées','on ne remplace pas ceux qui partent',RP)}
{result('→ l’investissement s’effondre, et très vite')}</div>''', FB(4)),
 slide(f'''<div class="tag">En France, en 2009</div><div {MID}>
<p class="big" style="font-size:46px">La pire récession<br><span class="hl">depuis l'après-guerre</span></p>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:26px">{BIG('+0,6 %','consommation des ménages',GP,-1.5)}{BIG('−7,1 %','investissement',RP,1.5)}</div>
{row('caddie','Les ménages ont tenu','leurs dépenses ont même un peu augmenté',BP)}
{down('Les entreprises ont tout stoppé','leur investissement a chuté de 8 %',OP)}</div>''', FB(5)),
 slide(f'''<div class="tag">À retenir</div><div {MID}>
<p class="big" style="font-size:50px">En récession, c'est surtout<br><span class="hl">l'investissement qui plonge</span></p>
{row('caddie','La consommation résiste','on garde l’essentiel et on puise dans son épargne',GP)}
{down('L’investissement s’effondre','les entreprises annulent et reportent leurs projets',RP)}
{upr('Quand l’investissement repart','c’est souvent le signe que la crise se termine',BP)}
{quizblock}</div>''', FB(6)),
]

for k in P:
    P[k] = [x.replace(' 000', '\u00a0000').replace(' €', '\u00a0€').replace(' %', '\u00a0%') for x in P[k]]
