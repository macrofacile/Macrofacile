import numpy as np, json, scipy.signal as sg, wave
SR = 44100
dur = sum(json.load(open('reel/durs.json'))); N = int(SR*dur); t = np.arange(N)/SR
out = np.zeros(N); rng = np.random.default_rng(42)
bpm = 100; beat = 60/bpm; bar = 4*beat
m2f = lambda m: 440*2**((m-69)/12)
def add(sig, start, gain=1.0):
    i = max(0, int(start*SR))
    if i >= N: return
    j = min(N, i+len(sig)); out[i:j] += gain*sig[:j-i]
def rhodes(f, L):
    tt = np.arange(int(L*SR))/SR
    s = np.sin(2*np.pi*f*tt + 0.4*np.sin(2*np.pi*f*tt)*np.exp(-tt*6)) + 0.12*np.sin(2*np.pi*f*3*tt)*np.exp(-tt*10)
    return s*np.exp(-tt*1.1)*np.minimum(1, tt/.004)*np.minimum(1, (L-tt)/.03)*(1 + 0.12*np.sin(2*np.pi*5*tt))
def marimba(f, L=0.9):
    tt = np.arange(int(L*SR))/SR
    return (np.sin(2*np.pi*f*tt) + 0.3*np.sin(2*np.pi*f*4*tt)*np.exp(-tt*18))*np.exp(-tt*5.5)*np.minimum(1, tt/.003)*np.minimum(1, (L-tt)/.03)
def bass(f, L):
    tt = np.arange(int(L*SR))/SR
    return (np.sin(2*np.pi*f*tt) + 0.25*np.sin(4*np.pi*f*tt))*np.exp(-tt*2.2)*np.minimum(1, tt/.01)*np.minimum(1, (L-tt)/.02)
def kick():
    tt = np.arange(int(.35*SR))/SR; f = 45 + 90*np.exp(-tt*28)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*8)*np.minimum(1, tt/.002)
def snap():
    n = int(.18*SR); nz = sg.lfilter(*sg.butter(2, [1200/(SR/2), 6000/(SR/2)], 'band'), rng.normal(0, 1, n))
    return nz*np.exp(-np.arange(n)/SR*28)*np.minimum(1, np.arange(n)/SR/.003)
def hat(open_=False):
    n = int((.12 if open_ else .05)*SR); nz = sg.lfilter(*sg.butter(2, [6000/(SR/2), 9500/(SR/2)], 'band'), rng.normal(0, 1, n))
    return nz*np.exp(-np.arange(n)/SR*(18 if open_ else 60))*np.minimum(1, np.arange(n)/SR/.002)
# Do majeur, chill-pop : Cmaj7 – Am7 – Fmaj7 – G6
chords = [[48, 55, 59, 64, 67], [45, 52, 55, 60, 64], [41, 53, 57, 60, 64], [43, 50, 55, 59, 64]]
hook = [(0, 76), (0.5, 79), (1.0, 81), (1.75, 79), (2.5, 76), (3.0, 74), (3.5, 72)]
K_, S_, Hc, Ho = kick(), snap(), hat(), hat(True)
nb = int(dur/bar)+1
for b in range(nb):
    st = b*bar; ch = chords[b % 4]; intro = b < 2
    for k, m in enumerate(ch[1:]):  # accords Rhodes en rythme syncopé
        for pos in (0, 1.5, 2.5):
            add(rhodes(m2f(m), beat*1.2), st + pos*beat + k*0.006, 0.05)
    if not intro:
        for pos, m in [(0, ch[0]-12), (1.5, ch[0]-12), (2, ch[0]), (3, ch[0]-12)]:
            add(bass(m2f(m), beat*0.9), st + pos*beat, 0.22)
        for q in range(4):
            if q in (0, 2): add(K_, st + q*beat, 0.55)
            if q in (1, 3): add(S_, st + q*beat, 0.16)
        add(K_, st + 2.5*beat, 0.3)
        for e in range(8):
            add(Ho if e == 7 else Hc, st + e*beat/2 + (0.02 if e % 2 else 0), 0.025 if e % 2 else 0.017)
    if b >= 4 and (b // 4) % 2 == 1 or b >= 12:  # mélodie marimba accrocheuse
        transpose = [0, -3, -7, -5][b % 4]
        for pos, m in hook:
            add(marimba(m2f(m + transpose)), st + pos*beat, 0.09)
rev = np.zeros(N)
for d, g in ((1499, .7), (1601, .68), (1733, .69), (1867, .67)):
    rev += sg.lfilter([1], np.r_[1, np.zeros(d-1), -g], out)
out = out + 0.08*rev/4
out = sg.lfilter(*sg.butter(4, 8500/(SR/2)), out)
out *= np.minimum(1, t/1.0)*np.minimum(1, (dur-t)/3.0)
out = out/np.max(np.abs(out))*0.8
st = np.stack([out, np.r_[np.zeros(300), out[:-300]]], 1)
w = wave.open('reel/music.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st*32767).astype('<i2').tobytes()); w.close(); print(dur)
