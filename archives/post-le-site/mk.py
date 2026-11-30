import sys
sys.argv=['x','#DDF1FB','.']
exec(open('../salaires/base.py').read().split("P = {}")[0])
P={}
exec(open('../salaires/head.py').read())
def ft(n,t=5): return f'<div class="foot">{LOGO_S}<div class="pill"><span style="color:{Y}">LE SITE</span><span>{n}/{t}</span></div></div>'
def phone(img,w=430,rot=-3):
    return f'<div style="display:flex;justify-content:center;transform:rotate({rot}deg)"><div style="width:{w}px;border:10px solid #121212;border-radius:56px;overflow:hidden;box-shadow:12px 18px 0 #121212;background:#fff;line-height:0"><img src="shots/{img}" style="width:100%;display:block"></div></div>'
TH2='#DDF1FB'
cov=f'''<div class="s" style="background:{TH2}"><div class="in" style="justify-content:space-between;gap:0">
<img src="logo.png" style="width:240px;transform:rotate(-4deg);align-self:flex-start">
<div style="display:flex;flex-direction:column;gap:48px;align-items:center">
<div style="background:#fff;border:6px solid {K};border-radius:44px;padding:26px 0 40px;width:860px;box-sizing:border-box;transform:rotate(-2deg);box-shadow:10px 18px 0 {K};font-weight:700;line-height:1.05;text-align:center;white-space:nowrap"><span style="font-size:124px;display:inline-block">LE SITE</span></div>
<div style="background:{Y};color:{K};border:5px solid {K};border-radius:999px;padding:14px 50px 22px;transform:rotate(2deg);box-shadow:7px 11px 0 {K};font-weight:700;font-size:66px;line-height:1">macrofacile.fr</div>
<div style="background:#FF6B6B;color:#fff;border:5px solid {K};border-radius:32px;padding:16px 40px 24px;transform:rotate(-1.5deg);box-shadow:7px 11px 0 {K};font-weight:700;font-size:62px;line-height:1.1;white-space:nowrap">Quiz, séries et lexique</div></div><div></div></div>{SWIPE}</div>'''
P['site']=[cov,
 slide(f'''<div class="tag">C'est quoi ?</div><div class="mid" style="gap:40px;margin:auto 0">
<p class="big" style="font-size:56px">Tout ce qu'on voit sur le compte,<br><span class="hl">réuni au même endroit</span></p>
{row('carton','Les séries','chaque thème expliqué pas à pas, comme sur Insta',VP)}
{row('up','Les quiz','10 questions par thème, avec une explication à chaque réponse',Y)}
{row('cle','Le lexique',"tous les mots de l'éco, définis simplement",GP)}</div>''', ft(2),TH2),
 slide(f'''<div class="tag">Teste-toi</div><div class="mid" style="gap:44px;margin:auto 0">
{phone('qc.png',500,-3)}
<p class="txt" style="font-size:42px">10 questions par thème,<br><b>et une explication à chaque réponse.</b></p></div>''', ft(3),TH2),
 slide(f'''<div class="tag">Un mot pas clair ?</div><div class="mid" style="gap:44px;margin:auto 0">
{phone('lexc.png',500,3)}
<p class="txt" style="font-size:42px">Tape-le dans le <b>lexique</b> :<br>définition simple + exemple.</p></div>''', ft(4),TH2),
 slide(f'''<div class="tag">Gratuit, sans inscription</div><div class="mid" style="gap:50px;margin:auto 0;align-items:center">
<p class="big" style="font-size:60px">Rendez-vous sur</p>
<div style="background:{K};color:#fff;border-radius:999px;padding:24px 70px 36px;font-weight:700;font-size:92px;line-height:1;transform:rotate(-2deg);box-shadow:10px 16px 0 #fff">macrofacile.fr</div>
<div style="background:{Y};border:5px solid {K};border-radius:999px;padding:14px 46px 22px;font-weight:700;font-size:52px;line-height:1;transform:rotate(2deg);box-shadow:7px 11px 0 {K}">Lien dans la bio ↑</div>
<p class="txt" style="font-size:40px;margin-top:10px">Sur téléphone ou ordi,<br><b>sans compte, sans pub.</b></p></div>''', ft(5),TH2),
]
CSS2=CSS.replace('../Fredoka.ttf','Fredoka.ttf')
import os; os.makedirs('slides',exist_ok=True)
for i,h in enumerate(P['site'],1):
    h=h.replace('../logo.png','../logo.png')
    open(f'slides/site-{i}.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{h}</body></html>')
print('ok')
