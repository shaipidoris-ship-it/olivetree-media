"""Episode 06 — The Fox and the Stork."""
from kit import *
from chars6 import *
import bgs6
import engine as _eng
import sc_ep05 as e5
from sc_ep05 import fox_walk_legs, sparkle
from bgs6 import lights, garland, DEN_G, TER_G, DEN_T, TER_T

SUBTITLE = "The Fox and the Stork"
_tc = e5.title_card5
e5.title_card5 = lambda cr, a, sub=SUBTITLE: _tc(cr, a, SUBTITLE)
s1 = e5.s1      # Glafka's opening (same staging every week, new lines)
s7 = e5.s7      # Glafka's goodnight

def frame(loc, tod, cam, **kw):
    if (cam[2] >= 1.3 or loc == 'stream') and 'layers' not in kw: kw['layers'] = ('back', 'main')
    return _eng.frame(loc, tod, cam, **kw)

GY = 960; TOP = GY-108            # ground, table surface
FS, SS = 0.88, 0.95               # fox / stork scale
REST, RA = (62, -372), 0.12       # stork's resting head
DG = garland(*DEN_G); TG = garland(*TER_G)

def swalk(ph, amp=1.0):           # stork walk cycle
    a = 2*math.pi*ph
    return [(0.36*amp*math.sin(a), -0.7*amp*max(0, math.sin(a+1.2))), (0.36*amp*math.sin(a+math.pi), -0.7*amp*max(0, math.sin(a+math.pi+1.2)))]
ONELEG = [(0.02, -0.02), (0.95, -2.25)]
def S_(x, y, f, t, c, bl, **kw):
    P = dict(x=x, y=y, s=SS, f=f, eye=blink_at(t, bl), mouth=c.mouth('LELA', t), head=(REST[0]+3*math.sin(t*1.1), REST[1]+3*math.sin(t*1.7)), ha=RA+0.03*math.sin(t*0.9), look=(0.5, 0.2))
    P.update(kw); return P
def dip(P, tip, ha, k):           # blend the head toward a beak target
    h1 = head_for_tip(P['x'], P['y'], P['f'], P['s'], tip, ha); h0 = P['head']
    P['head'] = (lerp(h0[0], h1[0], k), lerp(h0[1], h1[1], k)-18*math.sin(math.pi*k)); P['ha'] = lerp(P['ha'], ha, k); return P
def F_(x, y, f, t, c, bl, **kw):
    P = dict(x=x, y=y, s=FS, f=f, reed=False, eye=blink_at(t, bl), mouth=c.mouth('ALEPOU', t), smile=0.8, look=(0.5, 0))
    P.update(kw); return P
def lap(P, t, k=1.0, L=24):       # fox lapping soup: head down over the dish
    n = 0.06*math.sin(t*13)
    P['lean'] = 0.98*k; P['hd'] = (0.30+n)*k; P['arms'] = [(-0.55*k, 0.5), (-0.75*k, 0.6)]; P['look'] = (0.5, 0.6)
    if k > 0.95: P['bite'] = tongue(L*(0.55+0.45*math.sin(t*13)), 0.75); P['mouth'] = 0.0
    return P
def motes(cr, x, y, t, k, f=-1):  # smell of soup drifting to a nose
    for j in range(3):
        ph = (t*0.5+j/3) % 1; xx = x-f*ph*170; yy = y-20*math.sin(ph*7+j)-ph*20
        cr.move_to(xx, yy); cr.curve_to(xx+14, yy-12, xx+26, yy+12, xx+44, yy); stroke(cr, (1, 0.96, 0.8, 0.8*k*math.sin(math.pi*ph)), 5)

# ======================= SCENE 2 — the invitation =======================
def s2():
    S = Scene('s2', 23.6); c = S.cues
    c.say('s2_01', 1.0); c.say('s2_02', 6.1); c.say('s2_03', 10.4); c.say('s2_04', 16.5); c.say('s2_05', 20.3)
    S.music += [(0.0, 6.0, 'theme_soft'), (6.1, 20.0, 'lagos_soft'), (20.1, 23.6, 'tension_soft')]
    S.fx(0.0, 'stream_on', 0.6); S.fx(0.0, 'birds_on', 0.4); S.fx(3.6, 'plop', 0.5)
    for k in range(9): S.fx(6.3+k*0.36, 'step', 0.15)
    sb = auto_blinks(211, 40, 3.2); fb = auto_blinks(212, 40, 3.0)
    SX, SY, FX, FY = 1440, 850, 1840, 890
    def lela(t):
        P = S_(SX, SY, 1, t, c, sb, legs=ONELEG)
        if 3.0 <= t < 5.6: dip(P, (SX+120, SY+4), 1.15, pulse(t, 3.0, 5.2, 0.6))
        if 6.1 <= t: P['look'] = (0.7, 0.2)
        if 16.4 <= t < 19.6:
            P['wing'] = 0.35*pulse(t, 16.4, 19.4, 0.4); P['ha'] = 0.02; P['hop'] = 0
            if t >= 18.2: P['happy'] = True
        return P
    def fxp(t): return lerp(2560, FX, clamp((t-6.0)/3.5)) if t < 9.5 else FX
    def fox(t):
        x = fxp(t); P = F_(x, FY, -1, t, c, fb)
        if t < 9.5: P['legs'] = fox_walk_legs(x/150); P['lean'] = 0.08; P['tail'] = 0.15*math.sin(t*7)
        if 10.4 <= t < 16.2:
            P['arms'] = [(1.3+0.35*math.sin(t*2.4), -0.9), (0.3, -0.5)]; P['brow'] = 0.5; P['tail'] = 0.15*math.sin(t*5)
            if 10.4 <= t < 11.6: P['arms'] = [(1.55+0.15*math.sin(t*14), 0.35+0.25*math.sin(t*14)), (0.2, -0.4)]
        if t >= 19.8:    # turns aside and giggles behind his paw
            P['f'] = 1; P['arms'] = [(1.75, -2.35+0.08*math.sin(t*20)), (0.4, -0.8)]; P['brow'] = 0.8; P['y'] = FY-4*abs(math.sin(t*12)); P['look'] = (-0.7, 0)
            if t >= 21.4: P['happy'] = True
        return P
    def d(t):
        def _d(cr, L):
            for j in range(3):
                ph = (t*0.35+j/3) % 1; ell(cr, SX, SY+4, 30+80*ph, 7+16*ph); stroke(cr, (1, 1, 1, 0.6*(1-ph)), 3)
            if 3.6 <= t < 5.4:
                ph = (t-3.6)/1.8; ell(cr, SX+120, SY+6, 60*ph, 13*ph); stroke(cr, (1, 1, 1, 0.8*(1-ph)), 3)
            stork(cr, lela(t), t); fox5(cr, fox(t), t)
        return _d
    S.shot(0, 6.0, lambda lt, t: frame('stream', 'morning', campath(t, 0, 5.8, (1450, 560, 1.0), (1490, 690, 1.55)), draw=d(t), fade=1-ramp(t, 0, 0.7)))
    S.shot(6.0, 10.2, lambda lt, t: frame('stream', 'morning', campath(t, 6.0, 9.8, (1800, 620, 1.1), (1650, 690, 1.35)), draw=d(t)))
    S.shot(10.2, 16.2, lambda lt, t: frame('stream', 'morning', campath(t, 10.2, 16.2, (1660, 700, 1.4), (1700, 700, 1.55)), draw=d(t)))
    S.shot(16.2, 19.8, lambda lt, t: frame('stream', 'morning', campath(t, 16.2, 19.8, (1490, 640, 1.8), (1490, 630, 1.9)), draw=d(t)))
    S.shot(19.8, 23.6, lambda lt, t: frame('stream', 'morning', campath(t, 19.8, 23.6, (FX, 700, 1.8), (FX+10, 690, 2.0)), draw=d(t), fade=ramp(t, 23.0, 23.6)))
    return S

# ======================= SCENE 3 — dinner at the fox's house =======================
DSX, DFX = DEN_T-268, DEN_T+268
PS, PF = DEN_T-80, DEN_T+84          # the two plates
def s3():
    S = Scene('s3', 28.2); c = S.cues
    c.say('s3_01', 0.8); c.say('s3_02', 6.3); c.say('s3_03', 9.0); c.say('s3_04', 12.9); c.say('s3_05', 17.5); c.say('s3_06', 19.7); c.say('s3_07', 23.9)
    S.music += [(0.0, 8.8, 'theme_soft'), (9.0, 15.4, 'tension_soft'), (15.5, 23.4, 'lagos_soft'), (23.6, 28.2, 'lullaby')]
    S.fx(0.0, 'fire_on', 0.5); S.fx(0.0, 'crickets_on', 0.35)
    TAPS = (10.95, 11.6, 12.25, 13.5, 14.2)
    for tt in TAPS: S.fx(tt, 'clack', 0.5)
    for tt in (15.7, 16.3, 16.9): S.fx(tt, 'slurp', 0.8)
    sb = auto_blinks(311, 40, 3.2); fb = auto_blinks(312, 40, 3.0)
    def lela(t):
        P = S_(DSX, GY, 1, t, c, sb)
        if t < 9.0: P['look'] = (0.6, 0.6); P['wing'] = 0.0
        if 9.6 <= t < 15.4:
            b = max([math.exp(-((t-x)/0.10)**2) for x in TAPS]); k = pulse(t, 9.6, 15.4, 0.7)
            dip(P, (PS, TOP-4-34*(1-b)), 0.95, k); P['look'] = (0.7, 0.5)
            if t >= 12.6: P['wide'] = 1.15; P['brow'] = -0.4
        if 15.4 <= t < 23.8: P['look'] = (0.6, 0.5); P['brow'] = -0.5; P['ha'] = 0.22; P['head'] = (56, -358+2*math.sin(t*1.5))
        if t >= 23.8: P['brow'] = -0.35; P['look'] = (0.6, 0.1)
        if t >= 25.6: P['ha'] = 0.12+0.30*pulse(t, 25.6, 27.2, 0.4); P['eye'] = min(P['eye'], 0.6)   # polite little bow
        return P
    def fox(t):
        P = F_(DFX, GY, -1, t, c, fb, look=(0.6, 0.2))
        if t < 6.0: P['arms'] = [(1.1+0.2*math.sin(t*2), -0.7), (0.3, -0.5)]; P['tail'] = 0.12*math.sin(t*4)
        if 6.2 <= t < 8.8: P['arms'] = [(1.4, -0.3), (1.1, -0.3)]; P['brow'] = 0.5
        if 8.8 <= t < 15.2: P['arms'] = [(1.75, -2.35), (0.4, -0.8)]; P['brow'] = 0.7; P['smile'] = 1.0
        if 15.2 <= t < 17.6: lap(P, t, ramp(t, 15.2, 15.5)*(1-ramp(t, 17.25, 17.55)))
        if 17.6 <= t < 19.4: P['happy'] = True; P['arms'] = [(0.9, -1.9+0.3*math.sin(t*10)), (0.3, -0.5)]; P['smile'] = 1.0
        if 19.6 <= t < 23.6:
            P['brow'] = 0.8; P['arms'] = [(1.3, -0.6), (0.3, -0.5)]; P['smile'] = 1
            if t >= 21.8: P['happy'] = True; P['hd'] = -0.2; P['y'] = GY-5*abs(math.sin(t*13)); P['arms'] = [(0.7, -1.9), (0.6, -1.8)]
        return P
    def d(t):
        def _d(cr, L):
            lights(cr, t, DG); steam(cr, 1650, 790, t, 1.0, 1.2)
            table(cr, DEN_T, GY)
            rp = 1.0 if 10.9 <= t < 14.8 else 0.0
            plate(cr, PS, TOP, 64, 1.0, t, rp); plate(cr, PF, TOP, 64, 1-0.9*ramp(t, 15.5, 17.3), t, 1.0 if 15.5 < t < 17.3 else 0)
            if t < 15.4: steam(cr, PS, TOP-14, t, 0.9, 0.7); steam(cr, PF, TOP-14, t+1, 0.9, 0.7)
            else: steam(cr, PS, TOP-14, t, 0.7, 0.7)
            stork(cr, lela(t), t); fox5(cr, fox(t), t)
        return _d
    two = (DEN_T, 740, 1.5)
    S.shot(0, 4.0, lambda lt, t: frame('den', 'sunset', campath(t, 0, 4.0, (1330, 620, 1.0), (1290, 680, 1.25)), draw=d(t), fade=1-ramp(t, 0, 0.6)))
    S.shot(4.0, 6.1, lambda lt, t: frame('den', 'sunset', campath(t, 4.0, 6.1, (DEN_T, 775, 1.95), (DEN_T, 785, 2.1)), draw=d(t)))
    S.shot(6.1, 9.0, lambda lt, t: frame('den', 'sunset', campath(t, 6.1, 9.0, two, (DEN_T, 745, 1.55)), draw=d(t)))
    S.shot(9.0, 15.2, lambda lt, t: frame('den', 'sunset', campath(t, 9.0, 13.0, (DSX+110, 730, 1.7), (DSX+130, 760, 2.0)), draw=d(t)))
    S.shot(15.2, 19.5, lambda lt, t: frame('den', 'sunset', campath(t, 15.2, 19.5, (DFX-90, 760, 1.9), (DFX-80, 740, 1.9)), draw=d(t)))
    S.shot(19.5, 23.6, lambda lt, t: frame('den', 'sunset', campath(t, 19.5, 23.6, two, (DEN_T, 735, 1.6)), draw=d(t)))
    S.shot(23.6, 28.2, lambda lt, t: frame('den', 'sunset', campath(t, 23.6, 28.2, (DSX+90, 690, 1.8), (DSX+90, 680, 2.0)), draw=d(t), fade=ramp(t, 27.6, 28.2)))
    return S

# ======================= SCENE 4 — Lela's idea =======================
def s4():
    S = Scene('s4', 24.0); c = S.cues
    c.say('s4_01', 0.8); c.say('s4_02', 5.0); c.say('s4_03', 8.0); c.say('s4_04', 12.9); c.say('s4_05', 17.1); c.say('s4_06', 20.6)
    S.music += [(0.0, 7.6, 'lullaby'), (10.2, 12.0, 'theme_soft'), (12.1, 20.2, 'lagos_soft'), (20.4, 24.0, 'tension_soft')]
    S.fx(0.0, 'crickets_on', 0.5); S.fx(3.2, 'rumble', 0.3); S.fx(4.45, 'rumble', 0.4); S.fx(10.3, 'chime', 0.5)
    sb = auto_blinks(411, 40, 3.2); fb = auto_blinks(412, 40, 3.0)
    def sx(t): return 1480+95*min(t, 4.6)
    MX = DEN_T+90; MFX = 1640
    def lelaN(t):
        x = sx(t); P = S_(x, 975, 1, t, c, sb, brow=-0.4, look=(0.4, 0.5))
        if t < 4.6: P['legs'] = swalk(x/170); P['ha'] = 0.32; P['head'] = (60+6*math.sin(x/170*4*math.pi), -352); P['eye'] = min(P['eye'], 0.7)
        elif t < 7.8: P['ha'] = 0.2; P['head'] = (58, -362)
        elif t < 10.3: P['ha'] = -0.15; P['look'] = (0.5, -0.8); P['wing'] = 0.75*ramp(t, 7.9, 8.5); P['brow'] = 0.3
        else: P['ha'] = -0.1; P['wide'] = 1.2 if t < 10.9 else 1; P['brow'] = 0.9; P['wing'] = 0.75; P['head'] = (62, -380); P['happy'] = t > 11.0; P['hop'] = 10*abs(math.sin((t-10.3)*9))*(t < 11.2)
        return P
    def dn(t):
        def _d(cr, L):
            fireflies(cr, t, 4, (1200, 500, 2500, 950), 18)
            stork(cr, lelaN(t), t)
            k = pulse(t, 3.1, 5.0, 0.2)
            if k > 0: tummy(cr, sx(t)-6, 975-SS*200, t, k)
            if t >= 10.3:
                k = pulse(t, 10.3, 12.0, 0.2); glow(cr, sx(t)+50, 975-SS*450, 70, (1, 0.95, 0.5), 0.6*k); sparkle(cr, sx(t)+50, 975-SS*450, t, k, 7)
        return _d
    def moon(cr):
        x, y, r = 985, 100, 38; glow(cr, x, y, 130, (1, 0.97, 0.8), 0.4)
        cr.new_path(); cr.arc(x, y, r, -0.5*math.pi-0.35, 0.5*math.pi-0.35+math.pi*0.0); cr.arc_negative(x-18, y-7, r*0.93, 0.5*math.pi-0.35, -0.5*math.pi-0.35); cr.close_path(); fill(cr, (1, 0.97, 0.84, 1))
    S.shot(0, 4.8, lambda lt, t: frame('grove', 'night', campath(t, 0, 4.8, (1680, 660, 1.2), (1900, 690, 1.3), lambda k: clamp(k)), draw=dn(t), screen=moon, fade=1-ramp(t, 0, 0.6)))
    S.shot(4.8, 12.0, lambda lt, t: frame('grove', 'night', campath(t, 4.8, 11.0, (sx(9)+50, 690, 1.7), (sx(9)+50, 650, 1.95)), draw=dn(t), fade=ramp(t, 11.6, 12.0)))
    def lelaM(t):
        x = lerp(700, MX, clamp((t-12.0)/1.6)) if t < 13.6 else MX
        P = S_(x, GY, 1, t, c, sb)
        if t < 13.6: P['legs'] = swalk(x/170)
        if 12.9 <= t < 16.8: P['wing'] = 0.45+0.1*math.sin(t*3) if t > 13.6 else 0; P['brow'] = 0.4
        if 16.8 <= t < 20.3: P['happy'] = t > 18
        if t >= 20.3:
            P['f'] = -1; P['x'] = MX-40; P['ha'] = 0.05; P['look'] = (0.3, 0.1); P['brow'] = 0.7; P['wing'] = 0.0
            if 22.6 <= t < 23.2: P['eye'] = 1-math.sin(math.pi*(t-22.6)/0.6)
            if t >= 23.2: P['happy'] = True
        return P
    def foxM(t):
        P = F_(MFX, GY, -1, t, c, fb)
        if 12.9 <= t < 16.9: P['hd'] = -0.1; P['look'] = (0.6, -0.2)
        if 17.0 <= t < 20.3:
            P['wide'] = 1.15; P['brow'] = 0.8; P['hd'] = -0.12; P['y'] = GY-16*abs(math.sin(t*7))*(t < 18.6); P['tail'] = 0.3*math.sin(t*12); P['arms'] = [(1.5, -1.2), (1.2, -1.2)]
            if t >= 18.4: P['happy'] = True; P['arms'] = [(0.5, -1.3+0.35*math.sin(t*9)), (0.3, -0.5)]   # rubs his tummy
        if t >= 20.3: P['f'] = 1; x = MFX+170*(t-20.3); P['x'] = x; P['legs'] = fox_walk_legs(x/150); P['tail'] = 0.2*math.sin(t*9)
        return P
    def dm(t):
        def _d(cr, L): fox5(cr, foxM(t), t); stork(cr, lelaM(t), t)
        return _d
    S.shot(12.0, 17.0, lambda lt, t: frame('den', 'morning', campath(t, 12.0, 16.0, (1400, 690, 1.2), (1480, 720, 1.5)), draw=dm(t), fade=1-ramp(t, 12.0, 12.5)))
    S.shot(17.0, 20.3, lambda lt, t: frame('den', 'morning', campath(t, 17.0, 20.3, (MFX-70, 740, 1.75), (MFX-60, 735, 1.85)), draw=dm(t)))
    S.shot(20.3, 24.0, lambda lt, t: frame('den', 'morning', campath(t, 20.3, 23.6, (MX-60, 720, 1.5), (MX-95, 640, 2.1)), draw=dm(t), fade=ramp(t, 23.6, 24.0)))
    return S

# ======================= SCENE 5 — dinner at the stork's house =======================
TSX, TFX = TER_T-262, TER_T+262
JS, JF = TER_T-76, TER_T+84
def jars(cr, t, L=None, fullS=1.0, rotF=0.0):
    """table with two jars; stork's beak goes inside hers."""
    table(cr, TER_T, GY); jar(cr, JF, TOP, 1.0, rotF)
    jar(cr, JS, TOP, fullS, 0, 'back')
    if L: stork(cr, L, t)
    jar(cr, JS, TOP, fullS, 0, 'front')
def s5():
    S = Scene('s5', 30.0); c = S.cues
    c.say('s5_01', 0.6); c.say('s5_02', 4.0); c.say('s5_03', 7.6); c.say('s5_04', 10.3); c.say('s5_05', 14.8); c.say('s5_06', 17.2); c.say('s5_07', 19.3); c.say('s5_08', 26.9)
    S.music += [(0.0, 3.6, 'race'), (3.8, 10.0, 'theme_soft'), (10.2, 18.9, 'lagos_soft'), (19.2, 30.0, 'tension_soft')]
    S.fx(0.0, 'sea_on', 0.5)
    for k in range(14): S.fx(0.1+k*0.2, 'step', 0.2)
    for tt in (4.2, 4.6, 5.0): S.fx(tt, 'snort', 0.2)
    S.fx(15.9, 'plop', 0.5); S.fx(16.7, 'slurp', 0.5); S.fx(20.6, 'tap', 0.5); S.fx(21.3, 'tap', 0.5); S.fx(25.9, 'pop', 0.6)
    sb = auto_blinks(511, 40, 3.2); fb = auto_blinks(512, 40, 3.0)
    def lela(t):
        P = S_(TSX, GY, 1, t, c, sb)
        if 7.4 <= t < 10.2: P['wing'] = 0.5*pulse(t, 7.4, 10.0, 0.3); P['brow'] = 0.5
        if 15.0 <= t < 17.3: dip(P, (JS, TOP-38+4*math.sin(t*9)), 1.5, pulse(t, 15.0, 17.2, 0.55)); P['look'] = (0.6, 0.6)
        if 17.3 <= t < 19.2: P['happy'] = True; P['ha'] = -0.05
        if 19.2 <= t < 26.6: P['look'] = (0.8, 0.4)
        if t >= 26.6: P['brow'] = 0.6; P['ha'] = 0.2; P['wing'] = 0.3*pulse(t, 26.8, 29.4, 0.3)
        return P
    def wob(t): return 0.05*math.sin(t*16)*(pulse(t, 20.4, 22.0, 0.15)+pulse(t, 24.9, 26.0, 0.1))
    def fox(t):
        x = lerp(2560, TFX, clamp(t/3.0)); P = F_(x, GY, -1, t, c, fb)
        if t < 3.0:
            P['legs'] = fox_walk_legs(x/210, 1.9); P['lean'] = 0.35; P['tail'] = -0.2+0.15*math.sin(t*12); P['y'] = GY-12*abs(math.sin(x/210*2*math.pi)); P['arms'] = [(0.9*math.sin(t*15), -1.2), (-0.9*math.sin(t*15), -1.2)]; P['smile'] = 1; P['wide'] = 1.1
        if 3.4 <= t < 5.4: P['hd'] = -0.2+0.08*math.sin(t*9); P['eye'] = 0.0; P['smile'] = 1
        if 5.4 <= t < 7.4: P['happy'] = True; P['arms'] = [(1.3, -2.0+0.1*math.sin(t*9)), (1.2, -1.9)]; P['tail'] = 0.25*math.sin(t*10)
        if 7.4 <= t < 12.0: P['tail'] = 0.2*math.sin(t*8); P['smile'] = 1; P['look'] = (0.6, 0.1)
        if 12.0 <= t < 19.2: P['wide'] = 1.2; P['brow'] = -0.4; P['look'] = (0.6, 0.6); P['smile'] = 0.1; P['hd'] = 0.05
        if 19.2 <= t < 26.6:
            # 1) pushes with the nose on the rim  2) stretches his tongue  3) squeezes one eye shut and tries once more
            a = pulse(t, 20.0, 22.1, 0.35); b = pulse(t, 22.3, 24.5, 0.35); e = pulse(t, 24.7, 26.1, 0.3)
            P['brow'] = -0.6; P['look'] = (0.6, 0.7); P['smile'] = 0.0
            P['lean'] = 0.50*a+0.36*b+0.50*e; P['hd'] = 0.16*a+0.04*b+0.16*e+0.04*math.sin(t*16)*(a+e)
            P['arms'] = [(0.75*(a+b+e), 0.3), (0.6*(a+b+e), 0.3)]; P['y'] = GY-6*a*abs(math.sin(t*8))
            if b > 0.3: P['bite'] = tongue(64*b*(0.8+0.2*math.sin(t*9)), 1.15)
            if e > 0.5: P['eye'] = 0.0
        if t >= 26.6: P['brow'] = -0.8; P['look'] = (0.3, 0.6); P['smile'] = -0.5; P['earl'] = -2.2; P['hd'] = 0.12; P['tail'] = -0.3
        return P
    def d(t):
        def _d(cr, L):
            lights(cr, t, TG, 0.6)
            if t < 10.2: table(cr, TER_T, GY); stork(cr, lela(t), t)
            else: jars(cr, t, lela(t), 1-0.45*ramp(t, 15.9, 17.0), wob(t))
            fox5(cr, fox(t), t)
            if 3.3 <= t < 7.4: motes(cr, TFX-200, GY-FS*280, t, pulse(t, 3.3, 7.4, 0.4))
            if 5.4 <= t < 7.2: sparkle(cr, TFX-10, GY-FS*390, t, 1, 4)
        return _d
    two = (TER_T, 735, 1.5)
    S.shot(0, 3.4, lambda lt, t: frame('terrace', 'late', campath(t, 0, 3.2, (1800, 640, 1.2), (1500, 690, 1.3)), draw=d(t), fade=1-ramp(t, 0, 0.5)))
    S.shot(3.4, 7.4, lambda lt, t: frame('terrace', 'late', campath(t, 3.4, 7.4, (TFX-20, 720, 1.8), (TFX-20, 715, 1.95)), draw=d(t)))
    S.shot(7.4, 10.2, lambda lt, t: frame('terrace', 'late', campath(t, 7.4, 10.2, (TSX+50, 580, 2.3), (TSX+50, 570, 2.4)), draw=d(t)))
    S.shot(10.2, 14.6, lambda lt, t: frame('terrace', 'late', campath(t, 10.2, 13.6, (TER_T, 800, 2.4), two), draw=d(t)))
    S.shot(14.6, 19.2, lambda lt, t: frame('terrace', 'late', campath(t, 14.6, 19.2, (TSX+90, 720, 1.8), (TSX+95, 715, 1.9)), draw=d(t)))
    S.shot(19.2, 26.6, lambda lt, t: frame('terrace', 'late', campath(t, 19.2, 25.0, (TFX-110, 740, 1.8), (TFX-120, 745, 2.05)), draw=d(t)))
    S.shot(26.6, 30.0, lambda lt, t: frame('terrace', 'late', campath(t, 26.6, 30.0, two, (TER_T, 725, 1.6)), draw=d(t)))
    return S

# ======================= SCENE 6 — sorry, and a bowl just right for a fox =======================
def s6():
    S = Scene('s6', 33.2); c = S.cues
    c.say('s6_01', 0.5); c.say('s6_02', 3.9); c.say('s6_03', 7.5); c.say('s6_04', 10.8); c.say('s6_05', 15.6); c.say('s6_06', 18.6); c.say('s6_07', 24.0); c.say('s6_08', 28.9)
    S.music += [(0.0, 15.2, 'lullaby'), (15.4, 23.8, 'theme_soft'), (23.9, 28.6, 'lagos_soft'), (28.6, 33.2, 'village_dance')]
    S.fx(0.0, 'sea_on', 0.5); S.fx(2.75, 'rumble', 0.3); S.fx(21.4, 'chime', 0.4)
    for tt in (22.5, 23.1): S.fx(tt, 'slurp', 0.6)
    for k in range(9): S.fx(18.5+k*0.3, 'step', 0.12)
    S.fx(28.4, 'crickets_on', 0.4)
    sb = auto_blinks(611, 40, 3.2); fb = auto_blinks(612, 40, 3.0)
    def lela(t):
        P = S_(TSX, GY, 1, t, c, sb)
        if t < 7.2: P['look'] = (0.7, 0.4); P['brow'] = 0.1
        if 7.2 <= t < 10.6: P['brow'] = -0.4; P['ha'] = 0.25; P['head'] = (58, -360)
        if 10.6 <= t < 15.4: P['look'] = (0.7, 0.3); P['brow'] = 0.2
        if 15.4 <= t < 17.9:
            P['happy'] = t < 16.8; P['wing'] = 0.45*pulse(t, 15.5, 17.8, 0.3); P['brow'] = 0.6
        if 18.2 <= t < 21.2:
            x = lerp(480, 1000, (t-18.2)/3.0); P['x'] = x; P['legs'] = swalk(x/170); P['wing'] = 0.5; P['happy'] = True
        if 21.2 <= t < 23.8: P['happy'] = True; P['ha'] = 0.15
        if 24.0 <= t < 28.4: P['look'] = (0.7, 0.2); P['happy'] = t > 26.4
        if t >= 28.4:
            k = pulse(t, 29.0, 30.6, 0.5); dip(P, (JS, TOP-38+4*math.sin(t*9)), 1.5, k)
            if t >= 30.6: P['happy'] = True; P['ha'] = -0.05+0.08*math.sin(t*14); P['mouth'] = 0.5+0.5*math.sin(t*14); P['wing'] = 0.25
        return P
    def fox(t):
        P = F_(TFX, GY, -1, t, c, fb, smile=0.0)
        sad = dict(brow=-0.9, earl=-2.2, tail=-0.3, look=(0.3, 0.7))
        if t < 3.6: P.update(sad); P['arms'] = [(0.45, -1.5), (0.35, -1.5)]; P['hd'] = 0.08
        elif t < 7.2:
            P.update(sad); P['look'] = (0.6, 0.1); P['wide'] = 1.15 if t < 5 else 1; P['hd'] = 0.0; P['arms'] = [(1.1, -2.2), (0.3, -0.5)]
        elif t < 10.6: P.update(sad); P['hd'] = 0.15
        elif t < 15.4: P.update(sad); P['look'] = (0.6, 0.2); P['arms'] = [(0.9, -2.3), (0.8, -2.2)]; P['hd'] = 0.05+0.12*pulse(t, 10.8, 12.4, 0.3)
        elif t < 21.2: P['smile'] = 0.7; P['brow'] = 0.5; P['wide'] = 1.1
        elif t < 23.8:
            P['smile'] = 1; P['x'] = TFX+10
            if t < 22.2: P['happy'] = True; P['arms'] = [(1.5, -1.3), (1.2, -1.3)]; P['tail'] = 0.3*math.sin(t*11)
            else: lap(P, t, ramp(t, 22.2, 22.5)*(1-ramp(t, 23.5, 23.8)), 20); P['lean'] *= 0.80
        elif t < 28.4:
            P['smile'] = 1; P['brow'] = 0.5; P['tail'] = 0.2*math.sin(t*8); P['arms'] = [(1.3+0.3*math.sin(t*2.6), -0.9), (0.3, -0.5)]
            if t >= 26.6: P['happy'] = True; P['arms'] = [(2.4, -0.2), (0.3, -0.5)]
        else:
            P['smile'] = 1; P['x'] = TFX+10
            if t < 30.6: lap(P, t, ramp(t, 28.4, 28.6)*(1-ramp(t, 30.2, 30.6)), 20); P['lean'] *= 0.80
            else: P['happy'] = True; P['mouth'] = 0.4+0.4*math.sin(t*12); P['hd'] = -0.2; P['y'] = GY-5*abs(math.sin(t*11)); P['arms'] = [(0.7, -1.9), (0.6, -1.8)]
        return P
    def d(t, lk=0.6):
        def _d(cr, L):
            lights(cr, t, TG, lk)
            if t < 18.2: jars(cr, t, lela(t), 0.55)
            elif t < 21.2:
                P = lela(t); jars(cr, t, None, 0.55); stork(cr, P, t)
                bowl(cr, P['x']+92, GY-SS*205+3*math.sin(t*12), 0.9, 1, t); steam(cr, P['x']+92, GY-SS*260, t, 0.9, 0.8)
                for w, cc in ((24, OUT+(1,)), (17, STORK['body'])):   # wing tucked under the bowl
                    cr.move_to(P['x']+10, GY-SS*225); cr.curve_to(P['x']+30, GY-SS*180, P['x']+60, GY-SS*196, P['x']+100, GY-SS*200); stroke(cr, cc, w)
            else:
                table(cr, TER_T, GY); P = lela(t); fl = 0.55-0.3*ramp(t, 29.2, 31)
                jar(cr, JS, TOP, fl, 0, 'back'); stork(cr, P, t); jar(cr, JS, TOP, fl, 0, 'front')
                bowl(cr, JF, TOP+4, 0.98, 1, t, 1.0 if (22.4 < t < 23.6 or 28.5 < t < 30.3) else 0); steam(cr, JF, TOP-50, t, 0.9, 0.8)
            fox5(cr, fox(t), t)
            k = pulse(t, 2.7, 3.8, 0.2)
            if k > 0: tummy(cr, TFX, GY-FS*180, t, k)
            if 21.2 <= t < 22.2: sparkle(cr, JF, TOP-60, t, 1.0, 9)
            if t >= 28.4: fireflies(cr, t, 6, (700, 450, 2100, 900), 16)
        return _d
    two = (TER_T, 735, 1.5)
    S.shot(0, 7.2, lambda lt, t: frame('terrace', 'late', campath(t, 0, 7.0, (TFX-50, 730, 1.7), (TFX-40, 700, 2.05)), draw=d(t)))
    S.shot(7.2, 10.6, lambda lt, t: frame('terrace', 'late', campath(t, 7.2, 10.6, (TSX+60, 670, 1.8), (TSX+60, 655, 1.95)), draw=d(t)))
    S.shot(10.6, 15.4, lambda lt, t: frame('terrace', 'late', campath(t, 10.6, 15.4, two, (TER_T+60, 725, 1.7)), draw=d(t)))
    S.shot(15.4, 18.2, lambda lt, t: frame('terrace', 'late', campath(t, 15.4, 18.2, (TSX+60, 660, 1.8), (TSX+60, 655, 1.85)), draw=d(t)))
    S.shot(18.2, 21.2, lambda lt, t: frame('terrace', 'late', campath(t, 18.2, 21.2, (700, 690, 1.45), (1060, 700, 1.45), lambda k: clamp(k)), draw=d(t)))
    S.shot(21.2, 23.9, lambda lt, t: frame('terrace', 'late', campath(t, 21.2, 23.9, (TFX-90, 760, 1.8), (TFX-100, 765, 1.95)), draw=d(t)))
    S.shot(23.9, 28.4, lambda lt, t: frame('terrace', 'late', campath(t, 23.9, 28.4, two, (TER_T+10, 730, 1.58)), draw=d(t)))
    S.shot(28.4, 33.2, lambda lt, t: frame('terrace', 'blue', campath(t, 28.4, 33.2, (TER_T, 720, 1.5), (TER_T-20, 600, 1.02)), draw=d(t, 1.6), extra_grade=(1, 0.6, 0.3, 0.05), fade=max(1-ramp(t, 28.4, 28.9), ramp(t, 32.6, 33.2))))
    return S
