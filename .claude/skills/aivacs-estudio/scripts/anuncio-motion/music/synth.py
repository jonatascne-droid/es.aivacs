# Pista original para los reels: pop ligero de invierno a 112 BPM, sintetizada (sin muestras de terceros).
import numpy as np, wave, sys
SR = 48000
rng = np.random.default_rng(5)
dur = float(sys.argv[1]); out = sys.argv[2]
BPM = 112; beat = 60 / BPM; bar = 4 * beat
N = int((dur + 1.5) * SR)
mix = {k: np.zeros(N) for k in ('kick', 'clap', 'hat', 'bell', 'pluck', 'bass', 'jingle', 'pad')}
def add(track, t, sig):
    s = int(t * SR)
    if s >= N: return
    e = min(N, s + len(sig)); mix[track][s:e] += sig[:e - s]
def env(n, a=0.002, d=0.3):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)
def note(m): return 440 * 2 ** ((m - 69) / 12)
def pluck(f, length=0.6, bright=0.5):
    # Karplus-Strong
    n = int(SR * length); p = max(2, int(SR / f))
    buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = bright * buf[i % p] + (1 - bright) * 0.996 * buf[(i + 1) % p] if True else 0
    return out
def pluck_fast(f, length=0.5, decay=0.18):
    t = np.arange(int(SR * length)) / SR
    s = sum((1 / k) * np.sin(2 * np.pi * f * k * t) * np.exp(-t * k * 3 / decay / 4) for k in range(1, 6))
    return s * env(len(t), 0.003, decay)
def bell(f, length=1.8):
    t = np.arange(int(SR * length)) / SR
    parts = [(1, 1, 1.2), (2.76, .5, .5), (5.4, .25, .25), (8.93, .12, .15)]
    return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / d) for r, a, d in parts) * np.minimum(1, t / 0.002)
def kick():
    t = np.arange(int(SR * 0.35)) / SR
    f = 50 + 90 * np.exp(-t * 35)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)
def noise_hit(length, hp=True, decay=0.05):
    n = int(SR * length); x = rng.uniform(-1, 1, n)
    if hp: x = np.diff(x, prepend=0)
    return x * env(n, 0.001, decay)
def clap():
    s = np.zeros(int(SR * 0.25))
    for o in (0, 0.011, 0.022):
        h = noise_hit(0.2, True, 0.04 if o < 0.02 else 0.09); i = int(o * SR); s[i:i + len(h)] += h[:len(s) - i]
    k = 6; return np.convolve(s, np.ones(k) / k, 'same')
def jingle():
    n = int(SR * 0.16); t = np.arange(n) / SR
    x = np.diff(rng.uniform(-1, 1, n), prepend=0); x = np.diff(x, prepend=0)
    return x * (0.6 + 0.4 * np.sin(2 * np.pi * 38 * t)) * env(n, 0.004, 0.06)
def pad(freqs, length):
    t = np.arange(int(SR * length)) / SR
    s = sum(np.sin(2 * np.pi * f * t + np.sin(2 * np.pi * 0.3 * t) * 0.4) + 0.3 * np.sin(2 * np.pi * 2 * f * t) for f in freqs)
    a = np.minimum(1, t / 0.4) * np.minimum(1, (length - t) / 0.4)
    return s * a
# Progresión: Re – La – Si m – Sol (I–V–vi–IV)
CH = [[62, 66, 69], [57, 61, 64], [59, 62, 66], [55, 59, 62]]
ROOT = [38, 33, 35, 31]
MEL = [[74, 76, 78, 76], [73, 76, 73, 69], [74, 78, 81, 78], [74, 71, 74, 79]]
bars = int(dur / bar) + 1
hits = dur - 0.05  # golpe final
for b in range(bars):
    t0 = b * bar; ci = b % 4
    if t0 > hits: break
    intro = b < 2
    mix['pad'][0:0]
    add('pad', t0, pad([note(m) for m in CH[ci]], bar + 0.2))
    for s16 in range(16):
        t = t0 + s16 * beat / 4
        if t >= hits - 0.02: break
        m = CH[ci][[0, 1, 2, 1][s16 % 4]] + (12 if s16 % 8 >= 4 else 0)
        add('pluck', t, pluck_fast(note(m), 0.35, 0.12) * (1 if s16 % 4 == 0 else 0.7))
    for q in range(4):
        t = t0 + q * beat
        if t >= hits - 0.02: break
        if not intro: add('kick', t, kick())
        if q in (1, 3) and not intro: add('clap', t, clap())
        add('bell', t, bell(note(MEL[ci][q])) * (1.0 if q == 0 else 0.55))
        for e in (0, 0.5):
            tt = t + e * beat
            add('hat', tt, noise_hit(0.05, True, 0.012) * (0.6 if e else 0.35))
            if not intro or e: add('jingle', tt, jingle())
        if not intro:
            add('bass', t, pluck_fast(note(ROOT[ci]), beat * 0.95, 0.25))
            add('bass', t + beat / 2, pluck_fast(note(ROOT[ci] + 12), beat * 0.45, 0.12) * 0.6)
# Golpe final
add('kick', hits, kick() * 1.3)
add('clap', hits, clap())
add('pad', hits, pad([note(m) for m in CH[0]] + [note(74)], 1.4) * 1.2)
add('bell', hits, bell(note(74), 1.5) + bell(note(78), 1.5) * 0.6)
add('jingle', hits, np.concatenate([jingle() for _ in range(5)]) * 0.8)
lv = {'kick': .55, 'clap': .22, 'hat': .10, 'bell': .16, 'pluck': .16, 'bass': .30, 'jingle': .06, 'pad': .05}
m = sum(mix[k] / (np.abs(mix[k]).max() or 1) * lv[k] for k in mix)
m = m[:int((dur + 1.0) * SR)]
fade = int(0.15 * SR); m[:fade] *= np.linspace(0, 1, fade)
m = np.tanh(m * 1.4) / np.tanh(1.4)
m = m / np.abs(m).max() * 0.9
st = np.stack([m, np.concatenate([np.zeros(int(SR * 0.008)), m[:-int(SR * 0.008)]])], 1)  # pequeño ensanche estéreo
w = wave.open(out, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st * 32767).astype(np.int16).tobytes()); w.close()
print(out, round(len(m) / SR, 2))
