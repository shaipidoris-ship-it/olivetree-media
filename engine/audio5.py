"""Episode 05 soundtrack: reuses audio4/audio3 (mix levels, ducking). Background stays well under speech (checked at the end)."""
import sys
sys.path.insert(0, '/home/claude/fable')
import numpy as np, soundfile as sf, importlib
import audio, audio3, audio4
from audio import SR
audio3.MUS_GAIN.update({'tension_soft': 0.7, 'sting': 0.6, 'fanfare_soft': 0.6})

if __name__ == '__main__':
    order = [('sc_ep05', f) for f in ('s1', 's2', 's3', 's4', 's5', 's6', 's7')]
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
