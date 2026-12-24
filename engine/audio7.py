"""Episode 07 soundtrack: adds the cat's bell jingle, a soft 'mrrp', sniffs, a yawn and a bundle drop; reuses audio6/4/3 mixing.
Background stays well under speech (checked at the end)."""
import sys
sys.path.insert(0, '/home/claude/fable')
import numpy as np, soundfile as sf, importlib
import audio, audio3, audio6
from audio import SR, tvec, noise, lowpass, highpass, place, tick, hz
audio3.MUS_GAIN.update({'tension_soft': 0.7, 'sting': 0.6, 'heartbeat': 0.6, 'race': 0.45, 'village_dance': 0.7})

_sfx6 = audio3.sfx
def sfx(name):
    if name == 'jingle':
        out = np.zeros(int(0.9*SR))
        for k, st in enumerate((0.0, 0.12, 0.27)):
            t = tvec(0.6); s = np.zeros_like(t)
            for f, a in ((hz('E6'), 1.0), (hz('B6'), 0.6), (hz('E7')*1.01, 0.3)): s += a*np.sin(2*np.pi*f*t)*np.exp(-t*9)
            place(out, s*(0.22-k*0.04), st)
        return out
    if name == 'mrrp':
        d = 0.45; t = tvec(d); f = 360+120*np.sin(np.pi*t/d)
        s = np.sin(2*np.pi*np.cumsum(f)/SR)+0.3*np.sin(4*np.pi*np.cumsum(f)/SR)
        return lowpass(s*(0.6+0.4*np.sin(2*np.pi*22*t)), 0.2)*np.sin(np.pi*t/d)*0.25
    if name == 'sniff':
        out = np.zeros(int(0.6*SR))
        for st in (0.0, 0.22):
            t = tvec(0.14); place(out, highpass(noise(0.14), 0.25)*np.sin(np.pi*t/0.14)*0.35, st)
        return out
    if name == 'yawn':
        d = 1.1; t = tvec(d); f = 300-140*t/d
        s = np.sin(2*np.pi*np.cumsum(f)/SR)*0.5+lowpass(noise(d), 0.05)*0.8
        return s*np.sin(np.pi*t/d)**1.5*0.3
    if name == 'drop': return lowpass(audio.drum(0.2, 120, 0.6) if hasattr(audio, 'drum') else noise(0.2), 0.2)
    return _sfx6(name)
audio3.sfx = sfx; audio.sfx = sfx

if __name__ == '__main__':
    order = [('sc_ep07', f) for f in ('s1', 's2', 's3', 's4', 's5', 's6', 's7')]
    parts = []; vos = []; lens = []
    for m, f in order:
        S = getattr(importlib.import_module(m), f)()
        a, v = audio3.scene_audio(S); parts.append(a); vos.append(v); lens.append(len(a)/SR); print(f, round(len(a)/SR, 2), flush=True)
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
    print('total', len(full)/SR, 'part1 end (after s4)', sum(lens[:4]))
