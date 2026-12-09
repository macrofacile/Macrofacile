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
for t in [0.2,0.9, 5.8,6.2, 14.4,15.8,17.2,18.6, 22.8,28.6, 32.2,33.6,35.0, 40.4,41.1,41.5,41.9]: add(sfx,pop(),t,.45)
for t in [0.9,2.4,6.4,9.6,14.6,18.4,23.6,27.2,32.6,36.6,42.4]: add(sfx,blip(),t,.26)
add(sfx,rise(2.6),8.8,.5); add(sfx,ding(),11.4,.35)
add(sfx,rise(1.8),27.0,.45); add(sfx,ding(),28.8,.3); add(sfx,ding(),41.9,.45)
# musique 8 : pizzicato + glockenspiel + ukulélé, 116 bpm, Sol majeur, joyeuse
bpm=116; beat=60/bpm; bar=4*beat; mus=np.zeros(N)
def pizz(f,dur):
    n=int(dur*SR);t=np.arange(n)/SR;x=np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*2*f*t)+.15*np.sin(2*np.pi*3*f*t)
    return x*np.exp(-t*9)*np.minimum(1,t/.003)
def glock(f,dur):
    n=int(dur*SR);t=np.arange(n)/SR;x=np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*2.76*f*t)*np.exp(-t*8)
    return x*np.exp(-t*3.5)*np.minimum(1,t/.001)
def uke(f,dur):
    n=int(dur*SR);t=np.arange(n)/SR;x=np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*2*f*t)+.25*np.sin(2*np.pi*3*f*t)+.1*np.sin(2*np.pi*4*f*t)
    return x*np.exp(-t*6)*np.minimum(1,t/.004)
def kick():
    n=int(.2*SR);t=np.arange(n)/SR;f=110*np.exp(-t*30)+50;return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*16)
def shaker():
    n=int(.06*SR);x=rng.standard_normal(n);x=x-np.convolve(x,np.ones(3)/3,'same');t=np.arange(n)/SR;return x*np.minimum(1,t/.01)*np.exp(-t*60)
def snap():
    n=int(.08*SR);x=rng.standard_normal(n);x=x-np.convolve(x,np.ones(5)/5,'same');return x*np.exp(-np.arange(n)/SR*55)*.6
chords=[(196.0,(392.0,493.88,587.33)),(164.81,(329.63,392.0,493.88)),(130.81,(329.63,392.0,523.25)),(146.83,(369.99,440.0,587.33))]
mel=[783.99,880.0,987.77,880.0,783.99,659.25,783.99,587.33, 659.25,783.99,880.0,783.99,659.25,587.33,523.25,587.33,
     523.25,659.25,783.99,659.25,523.25,587.33,659.25,783.99, 739.99,880.0,739.99,587.33,659.25,739.99,880.0,587.33]
nb=int(D/bar)+1
for b in range(nb):
    t0=b*bar;r,ch=chords[b%4]
    for k,(st,m) in enumerate([(0,1),(1,1.5),(2,1),(3,1.5)]): add(mus,pizz(r*m,beat*.9),t0+st*beat,.45)
    for st in (0,1.5,2,3,3.5):
        for j,f in enumerate(ch): add(mus,uke(f,beat*.6),t0+st*beat+j*0.012,.07)
    add(mus,kick(),t0,.3);add(mus,kick(),t0+2*beat,.25)
    for k in (1,3): add(mus,snap(),t0+k*beat,.22)
    for k in range(8): add(mus,shaker(),t0+k*beat/2,.09 if k%2 else .05)
    if 1<=b<nb-1:
        for k in range(8): add(mus,glock(mel[(b%4)*8+k],beat*1.2),t0+k*beat/2,.11 if k%2==0 else .07)
fade=np.ones(N);fi=int(1*SR);fo=int(3*SR);fade[:fi]=np.linspace(0,1,fi);fade[-fo:]=np.linspace(1,0,fo);mus*=fade
mix=sfx*.9+mus*.65;mix=mix/np.max(np.abs(mix))*.89
w=wave.open('mix-paysriches.wav','w');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.stack([mix,mix],1)*32767).astype('<i2').tobytes());w.close();print('ok')
