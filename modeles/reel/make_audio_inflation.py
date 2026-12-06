# Bruitages + musique (composée, libre de droits) pour le reel LA CROISSANCE, 36 s
import numpy as np, wave
SR=44100; D=46.5; N=int(SR*D); rng=np.random.default_rng(11)
def env(n,a=0.005,r=0.2):
    t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-t/r)
def add(buf,sig,t0,g=1.0):
    i=int(t0*SR)
    if i>=len(buf): return
    j=min(len(buf),i+len(sig)); buf[i:j]+=sig[:j-i]*g
def tone(f,dur,a=0.005,r=0.2,h=(1,)):
    n=int(dur*SR); t=np.arange(n)/SR; return sum(np.sin(2*np.pi*f*k*t)/(k*k) for k in h)*env(n,a,r)
def pop(): n=int(.12*SR);t=np.arange(n)/SR;f=900*np.exp(-t*18)+300;return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.002,.04)
def blip(): return tone(1320,.15,.002,.05,(1,2))*.7+tone(1980,.15,.002,.04)*.4
def whoosh():
    n=int(.5*SR);x=rng.standard_normal(n);x=np.convolve(x,np.ones(30)/30,'same');t=np.arange(n)/n;return x*np.sin(np.pi*t)**2*.9
def rise(dur):  # montée pour le graphique
    n=int(dur*SR);t=np.arange(n)/SR;f=np.linspace(300,1100,n);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t/.05)*np.minimum(1,(dur-t)/.1)*.35
def vroom(dur):
    n=int(dur*SR);t=np.arange(n)/SR;f=70+90*np.sin(np.pi*t/dur)
    x=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.5+rng.standard_normal(n)*.15
    x=np.convolve(x,np.ones(40)/40,'same');return x*np.sin(np.pi*t/dur)**1.5*.8
def ding(): return tone(1568,1.2,.002,.5,(1,2,3))+tone(2093,1.2,.002,.4)*.5
sfx=np.zeros(N)
for t in [5.2,13.4,22.4,31.4,40.4]: add(sfx,whoosh(),t-.1,.6)
for t in [0.2,0.9, 5.8,6.0,9.8, 14.0,14.8,15.05,15.3,15.55,15.8,18.4, 23.0,27.0, 32.0,32.4,36.2, 40.4,41.1,41.5,41.9]: add(sfx,pop(),t,.45)
for t in [0.9,2.4,7.4,10.2,15.0,18.0,23.6,27.6,32.6,36.4,42.4]: add(sfx,blip(),t,.26)
add(sfx,rise(2.4),7.2,.5); add(sfx,ding(),9.8,.35)
n_=int(.5*SR);t_=np.arange(n_)/SR;add(sfx,np.sin(2*np.pi*np.cumsum(np.linspace(700,200,n_))/SR)*np.minimum(1,t_/.02)*np.minimum(1,(.5-t_)/.05)*.4,17.6,.6)
n2=int(2.4*SR);t2=np.arange(n2)/SR;add(sfx,np.sin(2*np.pi*np.cumsum(np.linspace(800,300,n2))/SR)*np.minimum(1,t2/.05)*np.minimum(1,(2.4-t2)/.1)*.3,33.4,.5); add(sfx,ding(),36.2,.35); add(sfx,ding(),41.9,.45)
# musique 7 : funk joyeux, 108 bpm, Mi mineur dorien -> E9 / A7, basse slap + clavinet + claps + charley
bpm=108; beat=60/bpm; bar=4*beat; mus=np.zeros(N)
def slap(f,dur):
    n=int(dur*SR);t=np.arange(n)/SR;x=np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*2*f*t)*np.exp(-t*20)+.25*np.sin(2*np.pi*3*f*t)*np.exp(-t*30)
    return np.tanh(1.6*x)*np.exp(-t*5)*np.minimum(1,t/.002)
def clav(f,dur):
    n=int(dur*SR);t=np.arange(n)/SR;x=np.sign(np.sin(2*np.pi*f*t))*.5+np.sin(2*np.pi*2*f*t)*.3
    x=np.convolve(x,np.ones(6)/6,'same');return x*np.exp(-t*14)*np.minimum(1,t/.002)
def kick():
    n=int(.22*SR);t=np.arange(n)/SR;f=120*np.exp(-t*28)+48;return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*14)
def clap():
    n=int(.14*SR);x=rng.standard_normal(n);x=x-np.convolve(x,np.ones(4)/4,'same');e=np.zeros(n)
    for o in (0,.01,.02): i=int(o*SR);e[i:]+=np.exp(-np.arange(n-i)/SR*40)
    return x*e*.5
def hat():
    n=int(.04*SR);x=rng.standard_normal(n);x=x-np.convolve(x,np.ones(2)/2,'same');return x*np.exp(-np.arange(n)/SR*120)
roots=[82.41,82.41,110.0,82.41]
voic=[(329.63,392.0,493.88,587.33),(329.63,392.0,493.88,587.33),(277.18,329.63,392.0,440.0),(329.63,392.0,493.88,587.33)]
bpat=[(0,1,.35),(.75,1,.25),(1.5,2,.3),(2,1,.3),(2.75,1.5,.25),(3.5,2,.3)]
mel=[659.25,783.99,880.0,783.99, 659.25,587.33,659.25,493.88, 554.37,659.25,739.99,659.25, 783.99,880.0,987.77,880.0]
nb=int(D/bar)+1
for b in range(nb):
    t0=b*bar;r=roots[b%4]
    for st,m,g in bpat: add(mus,slap(r*m,beat*.45),t0+st*beat,g)
    for st in (.5,1.25,2.5,3.25):
        for f in voic[b%4]: add(mus,clav(f,beat*.3),t0+st*beat,.035)
    add(mus,kick(),t0,.32);add(mus,kick(),t0+2.5*beat,.24)
    for k in (1,3): add(mus,clap(),t0+k*beat,.3)
    for k in range(8): add(mus,hat(),t0+k*beat/2,.12 if k%2 else .07)
    if 1<=b<nb-1:
        for k in range(4): add(mus,clav(mel[(b%4)*4+k],beat*.6)*1.4,t0+k*beat+(0.5*beat if k%2 else 0),.12)
fade=np.ones(N);fi=int(1*SR);fo=int(3*SR);fade[:fi]=np.linspace(0,1,fi);fade[-fo:]=np.linspace(1,0,fo);mus*=fade
mix=sfx*.9+mus*.6;mix=mix/np.max(np.abs(mix))*.89
w=wave.open('mix-inflation.wav','w');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.stack([mix,mix],1)*32767).astype('<i2').tobytes());w.close();print('ok')
