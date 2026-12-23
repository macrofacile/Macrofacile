import numpy as np, json, scipy.signal as sg, wave
SR = 44100
dur = sum(json.load(open('reel/durs.json')))
N = int(SR * dur)
t = np.arange(N) / SR
out = np.zeros(N)
bpm = 80; beat = 60 / bpm; bar = 4 * beat
def midi(m): return 440 * 2 ** ((m - 69) / 12)
# F major lofi : Fmaj7 Am7 Dm7 Bbmaj7 (C-ish feel, différent des précédents)
chords = [[53, 57, 60, 64], [57, 60, 64, 67], [50, 57, 60, 65], [46, 53, 57, 62]]
rng = np.random.default_rng(7)
def add(sig, start):
    i = max(0, int(start * SR))
    if i >= N: return
    j = min(N, i + len(sig)); out[i:j] += sig[: j - i]
# pad doux
for b in range(int(dur / bar) + 1):
    ch = chords[b % 4]; L = int(bar * SR * 1.05); tt = np.arange(L) / SR
    env = np.minimum(1, tt / 0.8) * np.minimum(1, (bar * 1.05 - tt) / 0.6).clip(0)
    sig = sum(np.sin(2 * np.pi * midi(m) * tt + 0.3 * np.sin(2 * np.pi * 0.25 * tt)) + 0.25 * np.sin(4 * np.pi * midi(m) * tt * 1.002) for m in ch)
    add(0.035 * env * sig, b * bar)
    # basse
    Lb = int(beat * 2 * SR); tb = np.arange(Lb) / SR
    for k in (0, 2):
        add(0.12 * np.sin(2 * np.pi * midi(ch[0] - 12) * tb) * np.exp(-tb * 1.6) * np.minimum(1, tb / 0.02), b * bar + k * beat)
# arpège « kalimba »
pattern = [0, 2, 1, 3, 2, 1, 3, 2]
for s in range(int(dur / (beat / 2))):
    b = int(s * beat / 2 / bar); ch = chords[b % 4]
    if rng.random() < 0.18: continue
    m = ch[pattern[s % 8]] + 12
    L = int(1.2 * SR); tt = np.arange(L) / SR
    sig = (np.sin(2 * np.pi * midi(m) * tt) + 0.3 * np.sin(2 * np.pi * midi(m) * 3.01 * tt) * np.exp(-tt * 8)) * np.exp(-tt * 3.2) * np.minimum(1, tt / 0.004)
    add(0.06 * sig * (0.8 + 0.2 * rng.random()), s * beat / 2 + rng.normal(0, 0.006))
# kick doux + shaker
for k in range(int(dur / beat)):
    L = int(0.35 * SR); tt = np.arange(L) / SR
    if k % 2 == 0:
        f = 50 + 70 * np.exp(-tt * 30)
        add(0.22 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9), k * beat)
    nz = sg.lfilter(*sg.butter(2, 6000 / (SR / 2), 'high'), rng.normal(0, 1, int(0.08 * SR)))
    for h in (0.5, 0):
        add(0.018 * nz * np.exp(-np.arange(len(nz)) / SR * 45) * (1.0 if h else 0.6), k * beat + h * beat)
# réverb simple
rev = np.zeros(N)
for d, gq in ((1557, .78), (1617, .76), (1491, .77), (1422, .75)):
    rev += sg.lfilter([1], np.r_[1, np.zeros(d - 1), -gq], out)
out = out + 0.12 * rev / 4
out = sg.lfilter(*sg.butter(2, 9000 / (SR / 2)), out)
fade = np.minimum(1, t / 1.0) * np.minimum(1, (dur - t) / 2.0)
out *= fade
out = out / np.max(np.abs(out)) * 0.8
st = np.stack([out, np.r_[np.zeros(300), out[:-300]]], 1)
w = wave.open('reel/music.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st * 32767).astype('<i2').tobytes()); w.close()
print(dur)
