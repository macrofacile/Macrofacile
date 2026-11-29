# Bruitages + musique (composée, libre de droits) pour le reel LA CROISSANCE, 36 s
import numpy as np, wave
SR=44100; D=46.0; N=int(SR*D); rng=np.random.default_rng(11)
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
for t in [5.2,13.4,23.0,32.0,40.0]: add(sfx,whoosh(),t-.1,.6)
for t in [0.2,0.9, 6.4,7.4, 14.0,17.0,20.0, 23.6,24.0,27.6, 32.6,35.8, 40.0,40.7,41.1,41.5]: add(sfx,pop(),t,.5)
for t in [0.9,2.4,6.4,10.0,14.4,17.4,20.4,25.0,28.4,33.4,36.4,42.0]: add(sfx,blip(),t,.28)
add(sfx,rise(2.4),24.6,.5); add(sfx,ding(),27.6,.3)
for k in range(14): add(sfx,tone(1800,.04,.001,.015),33.2+k*0.16,.2)
add(sfx,ding(),35.8,.45); add(sfx,ding(),41.5,.45)
# musique 6 : calypso steel drum, 116 bpm, Do majeur, C-F-G-C / Am-F-G-C
bpm=116; beat=60/bpm; bar=4*beat; mus=np.zeros(N)
def steel(f,dur):
    n=int(dur*SR);t=np.arange(n)/SR
    x=np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2*t)*np.exp(-t*6)+.35*np.sin(2*np.pi*f*3.01*t)*np.exp(-t*9)+.2*np.sin(2*np.pi*f*4.2*t)*np.exp(-t*14)
    return x*np.exp(-t*3.2)*np.minimum(1,t/.003)
def kick():
    n=int(.2*SR);t=np.arange(n)/SR;f=110*np.exp(-t*30)+50;return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*16)
def shk():
    n=int(.06*SR);x=rng.standard_normal(n);x=x-np.convolve(x,np.ones(3)/3,'same');return x*env(n,.003,.018)
def conga(f):
    n=int(.25*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(f*np.exp(-t*3))*t)*np.exp(-t*12)
chords=[(261.63,329.63,392.0),(174.61,220.0,261.63),(196.0,246.94,293.66),(261.63,329.63,392.0),(220.0,261.63,329.63),(174.61,220.0,261.63),(196.0,246.94,293.66),(261.63,329.63,392.0)]
bass=[65.41,87.31,98.0,65.41,55.0,87.31,98.0,65.41]
mel=[783.99,659.25,783.99,880.0, 698.46,880.0,1046.5,880.0, 783.99,987.77,1174.66,987.77, 1046.5,783.99,659.25,523.25,
     659.25,783.99,880.0,783.99, 698.46,659.25,587.33,698.46, 783.99,880.0,987.77,1174.66, 1046.5,1046.5,783.99,1046.5]
nb=int(D/bar)+1;cache={}
def st(f,d):
    k=(round(f,2),round(d,2))
    if k not in cache: cache[k]=steel(f,d)
    return cache[k]
for b in range(nb):
    c=chords[b%8];t0=b*bar
    for st_ in [0.5,1.5,2,3.5]:
        for f in c: add(mus,st(f,beat*.9),t0+st_*beat,.04)
    add(mus,tone(bass[b%8],beat*.9,.01,.3,(1,2)),t0,.34);add(mus,tone(bass[b%8]*1.5,beat*.6,.01,.2,(1,2)),t0+1.5*beat,.24);add(mus,tone(bass[b%8],beat*.9,.01,.3,(1,2)),t0+2*beat,.3);add(mus,tone(bass[b%8]*2,beat*.6,.01,.2,(1,2)),t0+3*beat,.22)
    for k in range(4): add(mus,kick(),t0+k*beat,.22)
    for k in range(8): add(mus,shk(),t0+k*beat/2,.10)
    add(mus,conga(330),t0+1.5*beat,.18);add(mus,conga(260),t0+3.5*beat,.18)
    if 1<=b<nb-1:
        for k in range(4): add(mus,st(mel[(b%8)*4+k],beat*1.1),t0+k*beat+(0.5*beat if k%2 else 0),.13)
fade=np.ones(N);fi=int(1*SR);fo=int(3*SR);fade[:fi]=np.linspace(0,1,fi);fade[-fo:]=np.linspace(1,0,fo);mus*=fade
mix=sfx*.9+mus*.62;mix=mix/np.max(np.abs(mix))*.89
w=wave.open('mix-salaires.wav','w');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.stack([mix,mix],1)*32767).astype('<i2').tobytes());w.close();print('ok')
