"""Episode 04 soundtrack: reuses audio3 (mix levels, ducking) and adds Tzitzi's bouzouki tune, the ant march,
a snowfall motif, fire crackle and door sounds. Background stays well under speech (checked at the end)."""
import sys
sys.path.insert(0, '/home/claude/fable')
import numpy as np, soundfile as sf, importlib
import audio, audio3
from audio import SR, tvec, noise, lowpass, highpass, drum, tick, place, addv, pad, pluck, hz, mbox, bouz, clar

TZ_MEL = ['A4', 'C#5', 'E5', 'C#5', 'D5', 'B4', 'A4', 'E4', 'F#4', 'A4', 'B4', 'C#5', 'B4', 'A4', 'E4', 'A4']
MARCH = ['D5', 'D5', 'A4', 'A4', 'B4', 'B4', 'A4', 'r', 'G4', 'G4', 'F#4', 'F#4', 'E4', 'E4', 'D4', 'r']

_cue3 = audio3.cue
def cue(name, d, seed=0):
    b = np.zeros(int(d*SR)+SR)
    if name == 'tzitzi_song':
        beat = 60/138/2; t = 0; i = 0
        while t < d:
            place(b, bouz(hz(TZ_MEL[i % 16]), 0.3), t, 0.34)
            if i % 4 == 0: place(b, pluck(hz('A2'), 0.4, 0.8, 6), t, 0.5)
            if i % 4 == 2: place(b, pluck(hz('E3'), 0.3, 0.8, 6), t, 0.35)
            if i % 2 == 1: place(b, tick(0.04, 0.25), t)
            t += beat; i += 1
        return b[:int(d*SR)]
    if name == 'march':
        beat = 60/112/2; t = 0; i = 0
        while t < d:
            n = MARCH[i % 16]
            if n != 'r': place(b, pluck(hz(n), 0.18, 1.2, 4.5), t, 0.4)
            if i % 2 == 0: place(b, pluck(hz(['D3', 'A2'][(i//2) % 2]), 0.25, 0.8, 6), t, 0.45)
            if i % 4 == 2: place(b, tick(0.05, 0.35), t)
            t += beat; i += 1
        return b[:int(d*SR)]
    if name == 'snowfall':
        place(b, pad([hz('E3'), hz('B3'), hz('G4')], d, 1.5, 1.2), 0, 1.0)
        mel = ['B5', 'G5', 'E5', 'F#5', 'D5', 'B4', 'E5', 'G5']
        for k in range(int(d/0.7)):
            place(b, mbox(hz(mel[k % 8]), 1.8), 0.3+k*0.7, 0.32)
        return b[:int(d*SR)]
    return _cue3(name, d, seed)

_amb3 = audio3.amb
def amb(name, d):
    n = int(d*SR)
    if name == 'fire_on':
        out = lowpass(noise(d), 0.02)*0.25; r = np.random.default_rng(11); tt = 0.1
        while tt < d-0.1:
            place(out, tick(0.03, r.uniform(0.2, 0.5)), tt); tt += r.uniform(0.08, 0.5)
        return out[:n]
    return _amb3(name, d)

_sfx3 = audio3.sfx
def sfx(name):
    if name == 'tune_far':
        b = np.zeros(int(4.0*SR)); beat = 60/138/2
        for i in range(14): place(b, bouz(hz(TZ_MEL[i]), 0.3), i*beat, 0.3)
        b = lowpass(b, 0.15); t = tvec(4.0); return b*np.sin(np.pi*np.clip(t/4.0, 0, 1))*1.4
    if name == 'laugh_small':
        return np.zeros(1)
    if name == 'knock': return addv(drum(0.18, 160, 0.9), lowpass(tick(0.05, 0.8), 0.3))
    if name == 'creak':
        d = 0.9; t = tvec(d); f = 320+120*np.sin(2*np.pi*1.3*t)
        s = np.sin(2*np.pi*np.cumsum(f)/SR)*(0.5+0.5*np.sign(np.sin(2*np.pi*38*t)))
        return highpass(s, 0.2)*np.sin(np.pi*t/d)*0.12
    return _sfx3(name)

audio3.cue = cue; audio3.amb = amb; audio3.sfx = sfx; audio.sfx = sfx
audio3.MUS_GAIN.update({'tzitzi_song': 0.45, 'march': 0.6, 'village_dance': 0.75, 'snowfall': 0.9})

if __name__ == '__main__':
    order = [('sc_ep04', f) for f in ('s1', 's2', 's3', 's4', 's5', 's6', 's7')]
    parts = []; vos = []
    for m, f in order:
        S = getattr(importlib.import_module(m), f)()
        a, v = audio3.scene_audio(S); parts.append(a); vos.append(v); print(f, round(len(a)/SR, 2), flush=True)
    full = np.concatenate(parts); vfull = np.concatenate(vos)
    bg = full-vfull
    w = SR//2; rs = []
    for i in range(0, len(full)-w, w):
        v = vfull[i:i+w]
        if np.sqrt(np.mean(v**2)) > 0.03:
            rs.append(20*np.log10(np.sqrt(np.mean(v**2))/(np.sqrt(np.mean(bg[i:i+w]**2))+1e-9)))
    rs = np.array(rs); print('speech over bg dB: median %.1f  p10 %.1f  min %.1f' % (np.median(rs), np.percentile(rs, 10), rs.min()))
    full = full/np.max(np.abs(full))*0.9
    sf.write('/home/claude/fable/out/soundtrack.wav', full, SR)
    print('total', len(full)/SR)
