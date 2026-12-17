"""Episode 06 soundtrack: adds slurp, plop, tummy rumble and a gentle sea; reuses audio4/audio3 (mix levels, ducking). Background stays well under speech (checked at the end)."""
import sys
sys.path.insert(0, '/home/claude/fable')
import numpy as np, soundfile as sf, importlib
import audio, audio3, audio4
from audio import SR, tvec, noise, lowpass, highpass, place, tick
audio3.MUS_GAIN.update({'tension_soft': 0.7, 'sting': 0.6, 'fanfare_soft': 0.6})

_sfx4 = audio3.sfx
def sfx(name):
    if name == 'slurp':
        d = 0.5; t = tvec(d); x = noise(d); x = lowpass(x, 0.25)-lowpass(x, 0.05)
        f = 380+900*(t/d)**1.5; w = np.sin(2*np.pi*np.cumsum(f)/SR)*0.25
        return (x*1.6+w)*(0.55+0.45*np.sin(2*np.pi*24*t))*np.sin(np.pi*t/d)**0.8*0.5
    if name == 'plop':
        d = 0.22; t = tvec(d); f = 320+700*(t/d)**2; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*14)*0.6
    if name == 'rumble':
        d = 1.2; t = tvec(d); f = 70+25*np.sin(2*np.pi*1.7*t)+12*np.sin(2*np.pi*5*t)
        s = np.sin(2*np.pi*np.cumsum(f)/SR)+0.6*np.sin(4*np.pi*np.cumsum(f)/SR)+0.4*np.sin(6*np.pi*np.cumsum(f)/SR)
        return s*(0.5+0.5*np.sin(2*np.pi*11*t))*np.sin(np.pi*t/d)*0.5
    return _sfx4(name)
_amb4 = audio3.amb
def amb(name, d):
    if name == 'sea_on':
        t = tvec(d); x = lowpass(noise(d), 0.12); return x*(0.45+0.55*np.sin(2*np.pi*0.14*t)**2)*0.9
    return _amb4(name, d)
audio3.sfx = sfx; audio.sfx = sfx; audio3.amb = amb

if __name__ == '__main__':
    order = [('sc_ep06', f) for f in ('s1', 's2', 's3', 's4', 's5', 's6', 's7')]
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
