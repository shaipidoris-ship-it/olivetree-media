"""Episode 07 — The Town Mouse and the Country Mouse."""
from kit import *
from chars7 import *
from chars2 import butterfly
import bgs3, bgs7
from bgs7 import (r_door, R_GY, R_DOOR, R_TABLE, R_TTOP, S_GY, S_DOOR, s_door_front, T_GY, T_BACK, T_LEFT,
                  CAKE, CHEESE, CANDLE, F7_GY, HOLE, HOLE_W, hole_path)
from bgs3 import road_y
import engine as _eng
import sc_ep05 as e5
from sc_ep05 import sparkle

SUBTITLE = "The Town Mouse and the Country Mouse"
_tc = e5.title_card5
e5.title_card5 = lambda cr, a, sub=SUBTITLE: _tc(cr, a, SUBTITLE)
s1 = e5.s1      # Glafka's opening (same staging every week, new lines)
s7 = e5.s7      # Glafka's goodnight

def frame(loc, tod, cam, **kw):
    if cam[2] >= 1.3 and 'layers' not in kw: kw['layers'] = ('back', 'main')
    return _eng.frame(loc, tod, cam, **kw)

RS = 0.85          # mouse scale in the meadow
TS = 1.0           # mouse scale on the table / floor
SS = 0.33          # mouse scale in the street / on the road

def mwalk(P, ph, amp=1.0):
    P['run'] = ph; P['hop'] = 4*amp*abs(math.sin(ph*math.pi*2)); P['arms'] = [(0.5+0.4*math.sin(ph*2*math.pi), -0.6), (0.5-0.4*math.sin(ph*2*math.pi), -0.6)]; return P
def wave(t, k=1.0): return (2.5+0.25*math.sin(t*9)*k, -0.5+0.45*math.sin(t*9)*k)

def world(cr, x, y, s, fn):
    """Draw a mouse-unit prop at a world point."""
    cr.save(); cr.translate(x, y); cr.scale(K*s, K*s); fn(cr, (0, 0)); cr.restore()

def moon(cr, x=1560, y=120, r=40):
    glow(cr, x, y, 140, (1, 0.97, 0.8), 0.4)
    cr.new_path(); cr.arc(x, y, r, -0.5*math.pi-0.35, 0.5*math.pi-0.35); cr.arc_negative(x-18, y-7, r*0.93, 0.5*math.pi-0.35, -0.5*math.pi-0.35); cr.close_path(); fill(cr, (1, 0.97, 0.84, 1))

def speedlines(cr, x, y, t, k, dirx=-1, seed=3):
    r = random.Random(seed)
    for i in range(6):
        yy = y+r.uniform(-60, 20); L = r.uniform(60, 140)
        cr.move_to(x-dirx*20, yy); cr.line_to(x-dirx*(20+L), yy); stroke(cr, (1, 1, 1, 0.7*k), r.uniform(3, 5))

# ======================= SCENE 2 — Fotis visits the country =======================
EX2, FX2 = 1440, 2010            # Elia / Fotis at the stone table
def s2():
    S = Scene('s2', 28.8); c = S.cues
    c.say('s2_01', 1.0); c.say('s2_02', 7.0); c.say('s2_03', 12.2); c.say('s2_04', 16.1); c.say('s2_05', 19.6); c.say('s2_06', 25.5)
    S.music += [(0.0, 6.8, 'theme_soft'), (7.0, 16.0, 'lagos_soft'), (16.1, 25.2, 'theme_soft'), (25.3, 28.8, 'tension_soft')]
    S.fx(0.0, 'birds_on', 0.45); S.fx(0.0, 'cicadas_on', 0.25); S.fx(1.4, 'creak', 0.4)
    for k in range(14): S.fx(7.3+k*0.3, 'step', 0.1)
    for tt in (19.9, 21.6, 23.3): S.fx(tt, 'pop', 0.6)
    S.fx(26.5, 'chew', 0.5)
    eb = auto_blinks(221, 40, 3.2); fb = auto_blinks(222, 40, 3.0)
    def ex(t):
        if t < 2.2: return R_DOOR[0]
        if t < 4.4: return lerp(R_DOOR[0], 1300, (t-2.2)/2.2)
        if t < 9.0: return 1300
        if t < 10.4: return lerp(1300, EX2, (t-9.0)/1.4)
        return EX2
    def elia(t):
        x = ex(t); P = M_('elia', x, R_GY, 1, t, c, eb, s=RS)
        if 2.2 <= t < 4.4 or 9.0 <= t < 10.4: mwalk(P, x/80)
        if 4.4 <= t < 7.0: P['look'] = (0.5, -0.5); P['hd'] = -0.15; P['sniff'] = 1.0; P['happy'] = 5.4 < t < 6.6
        if 7.0 <= t < 9.0: P['look'] = (0.9, 0); P['brow'] = 0.6; P['wide'] = 1.1
        if 10.4 <= t < 12.2: P['arms'] = [wave(t), (0.3, -0.5)]; P['happy'] = True
        if 12.2 <= t < 16.0: P['look'] = (0.8, 0); P['brow'] = 0.3 if t < 14.2 else -0.2
        if 16.0 <= t < 19.5:
            P['arms'] = [(2.2+0.2*math.sin(t*2), -0.4), (1.6, -0.3)] if t < 17.6 else [(1.3, 0.2), (0.3, -0.5)]; P['brow'] = 0.6
            if t >= 18.0: P['happy'] = True
        if 19.5 <= t < 25.3:
            P['look'] = (0.7, 0.5); P['brow'] = 0.5
            for tt in (19.9, 21.6, 23.3):
                if tt <= t < tt+0.9: P['arms'] = [(1.4, 0.3), (0.3, -0.5)]; P['happy'] = True
        if t >= 25.3: P['look'] = (0.8, 0.1); P['brow'] = 0.5; P['smile'] = 0.9
        return P
    def fxp(t): return lerp(3150, FX2, clamp((t-7.2)/4.4))
    def fotis(t):
        x = fxp(t); P = M_('fotis', x, R_GY, -1, t, c, fb, s=RS)
        P['hold'] = crumb_hold('suitcase') if t < 16.0 else None
        P['arms'] = [(0.15, -0.1), (0.3, -0.5)]
        if t < 11.6: mwalk(P, x/80); P['arms'][0] = (0.15+0.1*math.sin(t*6), -0.1)
        if 12.2 <= t < 13.6: P['arms'] = [(0.15, -0.1), (2.7, 0.7)]; P['happy'] = True; P['hd'] = -0.1          # tips his hat
        if 14.0 <= t < 16.0: P['look'] = (-0.6, -0.4); P['brow'] = 0.8; P['smile'] = 0.3; P['arms'] = [(0.15, -0.1), (1.0+0.3*math.sin(t*14), 0.9)]   # brushes dust off
        if 16.0 <= t < 25.3: P['look'] = (0.6, 0.3); P['smile'] = 0.6
        if 21.6 <= t < 25.3: P['brow'] = 0.6
        if t >= 25.3:
            P['hold'] = crumb_hold('seed'); P['arms'] = [(0.9, 1.5), (0.3, -0.5)]; P['look'] = (0.6, 0.6); P['brow'] = 0.9; P['smile'] = 0.15
            P['eye'] = min(P['eye'], 0.65)
            if t >= 27.2: P['chew'] = 1.0; P['smile'] = 0.0
        return P
    def d(t):
        def _d(cr, L):
            r_door(cr, ramp(t, 1.4, 2.2)*(1-ramp(t, 4.6, 5.4)), 'afternoon', 0.6)
            if t >= 16.0: world(cr, FX2+150, R_GY, RS, lambda cr, h: crumb_hold('suitcase')(cr, (0, -22)))
            if t >= 19.9:
                for k in range(9): seed(cr, R_TABLE-125+(k % 3)*28+(k//3)*10, R_TTOP-12-(k//3)*13, 2.2, 0.3*k)
            if t >= 21.6:
                for k in range(4): pea(cr, R_TABLE-15+k*30, R_TTOP-14-(k % 2)*12, 2.2)
            if t >= 23.3: blackberry(cr, R_TABLE+105, R_TTOP-28, 2.1)
            for tt, xx in ((19.9, R_TABLE-90), (21.6, R_TABLE+20), (23.3, R_TABLE+90)):
                if tt <= t < tt+0.8: sparkle(cr, xx, R_TTOP-40, t, 1-ramp(t, tt+0.4, tt+0.8), int(tt))
            if t >= 2.0: mouse7(cr, elia(t), t)
            mouse7(cr, fotis(t), t)
        return _d
    S.shot(0, 7.0, lambda lt, t: frame('roots', 'afternoon', campath(t, 0, 6.8, (1500, 700, 0.9), (1220, 760, 1.15)), draw=d(t), fade=1-ramp(t, 0, 0.7)))
    S.shot(7.0, 12.2, lambda lt, t: frame('roots', 'afternoon', campath(t, 7.0, 11.8, (1450, 760, 1.1), (1760, 770, 1.15)), draw=d(t)))
    S.shot(12.2, 16.0, lambda lt, t: frame('roots', 'afternoon', campath(t, 12.2, 16.0, (1990, 790, 1.7), (1990, 785, 1.8)), draw=d(t)))
    S.shot(16.0, 19.5, lambda lt, t: frame('roots', 'afternoon', campath(t, 16.0, 19.5, (1480, 790, 1.7), (1490, 785, 1.8)), draw=d(t)))
    S.shot(19.5, 25.3, lambda lt, t: frame('roots', 'afternoon', campath(t, 19.5, 25.3, (1720, 790, 1.35), (1720, 800, 1.5)), draw=d(t)))
    S.shot(25.3, 28.8, lambda lt, t: frame('roots', 'afternoon', campath(t, 25.3, 28.8, (1980, 780, 1.85), (1980, 775, 2.0)), draw=d(t), fade=ramp(t, 28.2, 28.8)))
    return S

# ======================= SCENE 3 — under the stars =======================
EX3, FX3 = 1250, 1580
def dream(cr, x, y, k, t):
    """Thought bubble with cheese, honey cake and a fig."""
    if k <= 0: return
    cr.save(); cr.translate(x, y); cr.scale(k, k)
    for i, (dx, dy, r) in enumerate(((150, 190, 12), (120, 150, 18), (80, 110, 26))): ell(cr, dx, dy, r, r*0.8); fill_stroke(cr, (1, 1, 1, 0.95), 3.5)
    pts = [(-190, 0, 80), (-110, -60, 90), (0, -80, 100), (110, -55, 90), (190, 0, 80), (120, 60, 80), (0, 70, 90), (-120, 60, 80)]
    for dx, dy, r in pts: ell(cr, dx, dy, r, r*0.8); fill_stroke(cr, (1, 1, 1, 1), 4)
    for dx, dy, r in pts: ell(cr, dx, dy, r-6, r*0.8-6); fill(cr, (1, 1, 1, 1))
    bob = 4*math.sin(t*3)
    cheese_wheel(cr, -130, 30+bob, 0.33); honey_cake(cr, 10, 40-bob, 0.36); fig(cr, 150, 30+bob, 0.6, True)
    cr.restore()
def s3():
    S = Scene('s3', 17.8); c = S.cues
    c.say('s3_01', 0.6); c.say('s3_02', 4.8); c.say('s3_03', 8.2); c.say('s3_04', 14.2)
    S.music += [(0.0, 4.6, 'lullaby'), (4.8, 13.8, 'lagos_soft'), (14.0, 17.8, 'theme_soft')]
    S.fx(0.0, 'crickets_on', 0.5); S.fx(9.0, 'chime', 0.2); S.fx(15.2, 'pop', 0.3)
    eb = auto_blinks(321, 40, 3.2); fb = auto_blinks(322, 40, 3.0)
    def elia(t):
        P = M_('elia', EX3, R_GY-34, 1, t, c, eb, s=RS, look=(0.3, -0.9), hd=-0.25)
        if t >= 4.8: P['look'] = (0.8, 0); P['hd'] = 0.0
        if 8.2 <= t < 14.0: P['look'] = (0.6, -0.4) if 9.0 < t < 13.6 else (0.8, 0); P['wide'] = 1.1 if t > 11 else 1
        if 14.0 <= t < 15.0: P['wide'] = 1.25; P['brow'] = 0.9; P['arms'] = [(1.5, 1.2), (1.3, 1.2)]
        if t >= 15.0: P['happy'] = True; P['hop'] = 14*abs(math.sin((t-15)*8))*(t < 16.4); P['arms'] = [(2.6, -0.2), (2.4, -0.2)]
        return P
    def fotis(t):
        P = M_('fotis', FX3, R_GY-34, -1, t, c, fb, s=RS, look=(0.3, -0.9), hd=-0.25)
        if t >= 4.6: P['look'] = (0.8, 0); P['hd'] = 0.0
        if 4.8 <= t < 8.0: P['arms'] = [(1.4+0.3*math.sin(t*2.5), -0.4), (0.3, -0.5)]; P['brow'] = 0.6
        if 8.0 <= t < 14.0:
            P['brow'] = 0.9; P['arms'] = [(2.3+0.2*math.sin(t*3), -0.3), (2.0, -0.3)]; P['hop'] = 6*abs(math.sin(t*5))
            if 12.4 <= t < 13.8: P['arms'] = [(2.9, 0.9), (2.7, 0.9)]; P['wide'] = 1.2   # "as big as your head!"
        if t >= 14.0: P['happy'] = t > 15.2; P['arms'] = [(1.2, -0.3), (0.3, -0.5)]
        return P
    def d(t):
        def _d(cr, L):
            fireflies(cr, t, 5, (500, 400, 2600, 950), 16)
            hay(cr, EX3, R_GY, 260, seed_=31); hay(cr, FX3, R_GY, 260, seed_=32)
            mouse7(cr, elia(t), t); mouse7(cr, fotis(t), t)
            dream(cr, 1420, 480, ramp(t, 9.0, 9.6)*(1-ramp(t, 13.6, 14.0)), t)
        return _d
    S.shot(0, 4.7, lambda lt, t: frame('roots', 'night', campath(t, 0, 4.7, (1420, 560, 0.95), (1420, 760, 1.3)), draw=d(t), screen=moon, fade=1-ramp(t, 0, 0.6)))
    S.shot(4.7, 8.1, lambda lt, t: frame('roots', 'night', campath(t, 4.7, 8.1, (1580, 800, 1.75), (1580, 795, 1.85)), draw=d(t)))
    S.shot(8.1, 14.0, lambda lt, t: frame('roots', 'night', campath(t, 8.1, 14.0, (1420, 690, 1.2), (1420, 700, 1.3)), draw=d(t)))
    S.shot(14.0, 17.8, lambda lt, t: frame('roots', 'night', campath(t, 14.0, 17.8, (1260, 800, 1.75), (1260, 790, 1.9)), draw=d(t), fade=ramp(t, 17.2, 17.8)))
    return S

# ======================= SCENE 4 — the town and the feast =======================
EX4, FX4 = 1390, 1650
CATX = 2010; CATS = 1.6
def feast_over(cr, t):
    """Redraw the food in front of Zuzu (she rises behind the table)."""
    honey_cake(cr, CAKE[0], CAKE[1], 1.0); cheese_wheel(cr, CHEESE[0], CHEESE[1], 1.0)
    candle(cr, CANDLE[0], CANDLE[1], t, 1.0, 1.0)
def s4():
    S = Scene('s4', 29.0); c = S.cues
    c.say('s4_01', 0.5); c.say('s4_02', 7.2); c.say('s4_03', 9.8); c.say('s4_04', 15.2); c.say('s4_05', 18.0); c.say('s4_06', 21.0); c.say('s4_07', 24.8)
    S.music += [(0.0, 6.4, 'race'), (6.6, 14.6, 'theme_soft'), (15.0, 24.4, 'village_dance'), (24.6, 26.4, 'tension_soft'), (26.4, 29.0, 'sting')]
    S.fx(0.0, 'birds_on', 0.4); S.fx(6.6, 'crickets_on', 0.4); S.fx(14.6, 'chime', 0.3)
    for k in range(8): S.fx(12.4+k*0.22, 'step', 0.08)
    for tt in (22.7, 23.6): S.fx(tt, 'chew', 0.5)
    eb = auto_blinks(421, 40, 3.2); fb = auto_blinks(422, 40, 3.0)
    # --- on the road
    def road(t):
        def _d(cr, L):
            for who, x0, hold in (('elia', 700, 'bundle'), ('fotis', 820, 'suitcase')):
                x = x0+170*t; P = M_(who, x, road_y(x), 1, t, c, eb if who == 'elia' else fb, s=SS)
                mwalk(P, x/(110*SS)); P['hold'] = crumb_hold(hold); P['arms'][0] = (0.2, -0.1) if hold == 'suitcase' else (2.3, 0.4)
                mouse7(cr, P, t)
        return _d
    S.shot(0, 6.6, lambda lt, t: frame('road', 'morning', campath(t, 0, 6.6, (1000, 1120, 1.5), (1880, 1120, 1.5), lambda k: clamp(k)), draw=road(t), fade=1-ramp(t, 0, 0.6)))
    # --- the town street at night
    def sx(who, t):
        x0, x1 = (1700, 2000) if who == 'elia' else (1800, 2110)
        if t < 7.4: return lerp(x0, x1, (t-6.6)/0.8)
        if t < 12.4: return x1
        return x1+(S_DOOR-x1+40)*clamp((t-12.4)/1.8)
    def street(t):
        def _d(cr, L):
            for who in ('fotis', 'elia'):
                x = sx(who, t)
                if x > S_DOOR-80: continue
                P = M_(who, x, S_GY, 1, t, c, eb if who == 'elia' else fb, s=SS)
                P['hold'] = crumb_hold('bundle' if who == 'elia' else 'suitcase')
                if who == 'fotis': P['arms'] = [(0.2, -0.1), (0.3, -0.5)]
                else: P['arms'] = [(2.3, 0.4), (0.3, -0.5)]
                if t < 7.4 or t >= 12.4: mwalk(P, x/(100*SS)); P['arms'][0] = (0.2, -0.1) if who == 'fotis' else (2.3, 0.4)
                if who == 'elia' and 7.2 <= t < 12.4: P['look'] = (0.3+0.4*math.sin(t*0.8), -0.8); P['hd'] = -0.25; P['wide'] = 1.2
                if who == 'fotis' and 9.8 <= t < 12.4: P['arms'] = [(0.2, -0.1), (2.2, -0.2)]; P['brow'] = 0.7
                if who == 'fotis' and 7.2 <= t < 9.8: P['f'] = -1; P['look'] = (0.8, 0); P['happy'] = True
                mouse7(cr, P, t)
        return _d
    def door_over(cr, L): s_door_front(cr, 'night')
    S.shot(6.6, 9.8, lambda lt, t: frame('street', 'night', campath(t, 6.6, 9.8, (2050, 800, 1.2), (2080, 830, 1.3)), draw=street(t), over=door_over, fade=1-ramp(t, 6.6, 7.0)))
    S.shot(9.8, 14.8, lambda lt, t: frame('street', 'night', campath(t, 9.8, 13.0, (2200, 860, 1.4), (2380, 900, 1.6)), draw=street(t), over=door_over, fade=ramp(t, 14.3, 14.8)))
    # --- on the table
    def tx(who, t):
        x0 = T_LEFT+40 if who == 'elia' else T_LEFT+120; x1 = EX4 if who == 'elia' else FX4; t0 = 16.6 if who == 'elia' else 16.9
        return lerp(x0, x1, clamp((t-t0)/(1.4 if who == 'elia' else 1.7)))
    def ty(who, t):
        t0 = 16.2 if who == 'elia' else 16.5
        return T_GY+260*(1-ramp(t, t0, t0+0.4))
    def tbl(t):
        def _d(cr, L):
            r = ramp(t, 25.0, 26.0)*0.62
            if r > 0:
                cat_peek(cr, CATX, T_BACK, r, dict(eye=ramp(t, 26.4, 27.0), look=(-0.6, 0.5), ear=0.5), t, CATS)
                feast_over(cr, t)
            else: candle(cr, CANDLE[0], CANDLE[1], t, 1.0, 1.0)
            for who in ('elia', 'fotis'):
                if t < (16.2 if who == 'elia' else 16.5): continue
                x = tx(who, t); P = M_(who, x, ty(who, t), 1, t, c, eb if who == 'elia' else fb, s=TS)
                moving = (16.6 if who == 'elia' else 16.9) <= t < (18.0 if who == 'elia' else 18.6)
                if moving: scurry(P, t)
                if who == 'elia':
                    if 18.0 <= t < 21.0: P['happy'] = True; P['arms'] = [(2.6, -0.2), (2.4, -0.2)]; P['hop'] = 12*abs(math.sin((t-18)*7))*(t < 19.6); P['look'] = (0.6, -0.2)
                    if 21.0 <= t < 22.6: P['look'] = (0.8, 0); P['brow'] = 0.5
                    if t >= 22.6: P['hold'] = crumb_hold('cake'); P['arms'] = [(0.9, 1.5), (0.3, -0.5)]; P['chew'] = 1.0; P['eye'] = min(P['eye'], 0.0 if 23.0 < t < 24.0 else 1.0); P['happy'] = 23.0 < t < 24.0
                else:
                    if 18.6 <= t < 21.0: P['f'] = -1; P['look'] = (0.6, 0); P['smile'] = 0.9
                    if 21.0 <= t < 22.6: P['f'] = -1; P['hd'] = 0.25*pulse(t, 21.0, 22.4, 0.3); P['arms'] = [(1.6, 0.2), (0.3, -0.5)]; P['happy'] = t > 21.5
                    if t >= 22.6: P['f'] = 1; P['hold'] = crumb_hold('cheese'); P['arms'] = [(0.9, 1.5), (0.3, -0.5)]; P['chew'] = 1.0
                if t >= 24.6: P['look'] = (0.6, 0.3)
                mouse7(cr, P, t)
        return _d
    S.shot(14.8, 18.0, lambda lt, t: frame('table', 'candle', campath(t, 14.8, 18.0, (900, 680, 1.0), (1350, 720, 1.1)), draw=tbl(t), fade=1-ramp(t, 14.8, 15.3)))
    S.shot(18.0, 21.0, lambda lt, t: frame('table', 'candle', campath(t, 18.0, 21.0, (1450, 760, 1.45), (1460, 755, 1.55)), draw=tbl(t)))
    S.shot(21.0, 24.6, lambda lt, t: frame('table', 'candle', campath(t, 21.0, 24.6, (1610, 770, 1.35), (1610, 765, 1.42)), draw=tbl(t)))
    S.shot(24.6, 29.0, lambda lt, t: frame('table', 'candle', campath(t, 24.6, 27.4, (1610, 760, 1.3), (1880, 760, 1.55)), draw=tbl(t)))
    return S

# ======================= SCENE 5 — Zuzu the cat =======================
def hole_eyes(cr, t, k=1.0, wide=1.0, xs=(HOLE[0]-62, HOLE[0]-4)):
    """Two pairs of eyes shining in the dark mouse hole (Elia left, Fotis right)."""
    if k <= 0: return
    for i, x in enumerate(xs):
        bl = blink_at(t, auto_blinks(500+i, 40, 2.6))
        y = HOLE[1]-110+(i*10)
        for dx in (-13, 13):
            ry = 15*wide*bl*k
            if ry < 1.5:
                cr.move_to(x+dx-10, y); cr.line_to(x+dx+10, y); stroke(cr, (0.9, 0.9, 0.85, 0.8*k), 3); continue
            ell(cr, x+dx, y, 11*wide, ry); fill(cr, (1, 1, 1, k)); ell(cr, x+dx+2, y+2, 5, min(ry, 6)); fill(cr, (0.08, 0.06, 0.05, k))
def s5():
    S = Scene('s5', 29.8); c = S.cues
    c.say('s5_01', 0.4); c.say('s5_02', 5.4); c.say('s5_03', 7.4); c.say('s5_04', 13.0); c.say('s5_05', 15.0); c.say('s5_06', 22.2); c.say('s5_07', 25.0)
    S.music += [(0.0, 5.2, 'tension_soft'), (5.3, 12.6, 'race'), (12.8, 15.0, 'heartbeat'), (15.0, 21.8, 'tension_soft'), (22.0, 26.8, 'theme_soft'), (27.2, 29.8, 'race')]
    for tt in (0.5, 1.2, 27.3, 27.7): S.fx(tt, 'jingle', 0.6)
    S.fx(2.6, 'mrrp', 0.5); S.fx(5.0, 'gasp', 0.3); S.fx(7.2, 'whoosh_m', 0.3); S.fx(9.2, 'whoosh_s', 0.5); S.fx(9.9, 'tumble', 0.3); S.fx(11.3, 'whoosh_l', 0.7)
    for k in range(6): S.fx(15.2+k*0.32, 'step', 0.1)
    S.fx(15.4, 'jingle', 0.4); S.fx(17.3, 'sniff', 0.45); S.fx(18.0, 'sniff', 0.45); S.fx(18.7, 'yawn', 0.6)
    for k in range(6): S.fx(20.0+k*0.32, 'step', 0.1)
    S.fx(27.6, 'gasp', 0.6); S.fx(28.1, 'whoosh_m', 0.6)
    eb = auto_blinks(521, 40, 3.2); fb = auto_blinks(522, 40, 3.0)
    # --- A/B/G: on the table
    def rise(t):
        if t < 7.2: return lerp(0.62, 1.0, ramp(t, 0.4, 2.0))
        if t < 10: return 1.0
        if t < 27.3: return 0.0
        return ramp(t, 27.3, 27.75)
    def catP(t):
        P = dict(eye=1, look=(-0.6, 0.5), tilt=0.15*pulse(t, 2.4, 4.8, 0.4), jingle=max(pulse(t, 0.4, 1.8, 0.2), pulse(t, 27.3, 28.2, 0.1)), ear=0.3)
        if 3.0 <= t < 4.8: P['sniff'] = 1
        if 7.2 <= t < 10: P['look'] = (-0.9, 0.4)
        if t >= 27.3: P['wide'] = 1.15; P['look'] = (-0.8, 0.5)
        return P
    def tpos(who, t):
        if t < 7.1: return (EX4 if who == 'elia' else FX4), T_GY
        if t < 10:      # dash for the edge, then over it
            x0 = EX4 if who == 'elia' else FX4; v = 560 if who == 'elia' else 760
            x = x0-v*(t-7.1)
            if x > T_LEFT: return x, T_GY
            dt = (T_LEFT-x)/v; return T_LEFT-60*dt, T_GY+900*dt*dt+120*dt
        # climb back up and creep toward the cake again
        t0 = 25.3 if who == 'elia' else 25.5; x1 = 820 if who == 'elia' else 1070
        if t < 28.1:
            y = T_GY+260*(1-ramp(t, t0, t0+0.4)); x = lerp(T_LEFT+40, x1, clamp((t-t0-0.4)/1.3)); return x, y
        x = x1-800*(t-28.1)
        if x > T_LEFT: return x, T_GY
        dt = (T_LEFT-x)/800; return T_LEFT-60*dt, T_GY+900*dt*dt+120*dt
    def tbl(t):
        def _d(cr, L):
            r = rise(t)
            if r > 0: cat_peek(cr, CATX, T_BACK, r, catP(t), t, CATS)
            feast_over(cr, t)
            for who in ('elia', 'fotis'):
                if t >= 25.0 and t < (25.3 if who == 'elia' else 25.5): continue
                x, y = tpos(who, t); P = M_(who, x, y, 1, t, c, eb if who == 'elia' else fb, s=TS)
                if t < 7.1:
                    P['wide'] = 1.25; P['brow'] = 0.9; P['look'] = (0.7, -0.6); P['shiver'] = 1 if t > 2.2 else 0
                    if who == 'fotis': P['f'] = 1
                    if who == 'elia':
                        P['arms'] = [(0.9, 1.5), (0.3, -0.5)] if t < 1.6 else [(1.3, 1.2), (1.1, 1.2)]
                        if t < 1.6: P['hold'] = crumb_hold('cake'); P['chew'] = 1.0
                    if who == 'fotis' and 5.4 <= t < 7.1: P['arms'] = [(2.6, -0.2), (2.4, -0.2)]; P['f'] = -1; P['look'] = (0.6, 0)
                elif t < 10:
                    P['f'] = -1; scurry(P, t, 1.6); P['wide'] = 1.2
                    if x <= T_LEFT: P['rot'] = -0.9*clamp((T_LEFT-x)/40)
                elif t < 28.1:
                    if y > T_GY+1: P['arms'] = [(2.6, -0.2), (2.4, -0.2)]
                    elif x < (820 if who == 'elia' else 1070)-2: mwalk(P, x/90); P['lean'] = 0.15; P['look'] = (0.6, 0)
                    else: P['look'] = (0.6, -0.1)
                    if t >= 27.4: P['hop'] = 60*math.sin(math.pi*clamp((t-27.4)/0.5)); P['wide'] = 1.3; P['brow'] = 1.0; P['arms'] = [(2.8, 0.3), (2.6, 0.3)]; P['look'] = (0.9, -0.5)
                else:
                    P['f'] = -1; scurry(P, t, 1.7); P['wide'] = 1.2
                    if x <= T_LEFT: P['rot'] = -0.9*clamp((T_LEFT-x)/40)
                mouse7(cr, P, t)
            if t < 1.9:   # the crumb Elia drops
                pass
            if 1.6 <= t < 2.4:
                k = (t-1.6)/0.8; world(cr, EX4+40, T_GY-170+170*k*k, TS, lambda cr, h: crumb_hold('cake')(cr, (0, 0)))
            if 7.1 <= t < 8.0:
                speedlines(cr, EX4-560*(t-7.1)+80, T_GY-120, t, 1-ramp(t, 7.6, 8.0), -1, 1); speedlines(cr, FX4-760*(t-7.1)+80, T_GY-120, t, 1-ramp(t, 7.6, 8.0), -1, 2)
        return _d
    S.shot(0, 5.4, lambda lt, t: frame('table', 'candle', campath(t, 0, 5.4, (1700, 700, 1.15), (1690, 690, 1.22)), draw=tbl(t)))
    S.shot(5.4, 7.2, lambda lt, t: frame('table', 'candle', campath(t, 5.4, 7.2, (1820, 770, 1.7), (1820, 765, 1.78)), draw=tbl(t)))
    S.shot(7.2, 9.7, lambda lt, t: frame('table', 'candle', campath(t, 7.2, 9.7, (1350, 740, 1.0), (1000, 760, 1.05)), draw=tbl(t)))
    # --- C/D/E/F: on the floor
    def fl_mouse(who, t):
        if t < 13.0:   # tumble down beside the leg, then dash into the hole
            t0 = 9.7 if who == 'elia' else 9.9
            if t < t0+0.5:
                k = clamp((t-t0)/0.5); return (lerp(620, 760, k), lerp(F7_GY-700, F7_GY, k*k), 'fall')
            v = 640 if who == 'elia' else 600
            x = 760+v*(t-t0-0.5)
            return (x, F7_GY, 'run') if x < HOLE[0]-40 else None
        if t < 22.0: return None
        x0 = HOLE[0]; x1 = HOLE[0]-150 if who == 'elia' else HOLE[0]+190
        return (lerp(x0, x1, ramp(t, 22.0 if who == 'elia' else 22.3, 22.9 if who == 'elia' else 23.2)), F7_GY, 'out')
    def catF(t):
        if t < 15.0 or t >= 22.6: return None
        P = dict(y=F7_GY, s=1.4, f=-1, eye=1, look=(-0.6, 0.4), jingle=0.5*pulse(t, 15.2, 16.6, 0.2))
        if t < 17.0: P['x'] = lerp(3600, 2250, (t-15.0)/2.0); P['walk'] = P['x']/360
        elif t < 20.0:
            P['x'] = 2250; P['crouch'] = ramp(t, 17.0, 17.4)*(1-ramp(t, 19.6, 20.0)); P['look'] = (-0.9, 0.5)
            if t < 18.6: P['sniff'] = 1; P['eye'] = 0.8
            else: P['yawn'] = pulse(t, 18.6, 19.8, 0.35); P['eye'] = 0.2 if P['yawn'] > 0.3 else 0.7
        else: P['f'] = 1; P['x'] = lerp(2250, 3800, (t-20.0)/2.4); P['walk'] = P['x']/360; P['eye'] = 0.7; P['tail'] = 0.3
        return P
    def flo(t):
        def _d(cr, L):
            inhole = 11.8 <= t < 22.6
            hole_eyes(cr, t, ramp(t, 12.0, 12.4)*(1-ramp(t, 21.8, 22.2)), 1.25 if t < 15.0 or 17.0 < t < 19.0 else 1.0)
            for who in ('elia', 'fotis'):
                m = fl_mouse(who, t)
                if not m: continue
                x, y, mode = m; P = M_(who, x, y, 1, t, c, eb if who == 'elia' else fb, s=TS)
                if mode == 'fall': P['rot'] = 2*math.pi*clamp((t-9.7)/0.5); P['wide'] = 1.2; P['arms'] = [(2.6, -0.2), (2.4, -0.2)]
                elif mode == 'run': scurry(P, t, 1.7); P['wide'] = 1.2; speedlines(cr, x-30, y-110, t, 1.0, 1, 3 if who == 'elia' else 4)
                else:
                    P['f'] = -1 if who == 'elia' else 1; P['look'] = (0.7, 0)
                    if who == 'elia': P['f'] = 1; P['brow'] = 0.4
                    if who == 'fotis':
                        P['f'] = -1
                        if t >= 22.2: P['arms'] = [(1.9, -0.4), (0.3, -0.5)]; P['brow'] = 0.6; P['smile'] = 0.9
                mouse7(cr, P, t)
            cp = catF(t)
            if cp: cat_body(cr, cp, t)
        return _d
    S.shot(9.7, 13.0, lambda lt, t: frame('floor', 'candle', campath(t, 9.7, 12.6, (1100, 760, 0.95), (1420, 820, 1.15)), draw=flo(t)))
    S.shot(13.0, 15.0, lambda lt, t: frame('floor', 'candle', campath(t, 13.0, 15.0, (1490, 930, 2.3), (1490, 935, 2.45)), draw=flo(t)))
    S.shot(15.0, 17.0, lambda lt, t: frame('floor', 'candle', campath(t, 15.0, 17.0, (1900, 760, 0.95), (1750, 780, 1.0)), draw=flo(t)))
    S.shot(17.0, 20.0, lambda lt, t: frame('floor', 'candle', campath(t, 17.0, 20.0, (1640, 840, 1.35), (1640, 850, 1.45)), draw=flo(t)))
    S.shot(20.0, 22.0, lambda lt, t: frame('floor', 'candle', campath(t, 20.0, 22.0, (1800, 780, 1.0), (1700, 800, 1.0)), draw=flo(t)))
    S.shot(22.0, 25.0, lambda lt, t: frame('floor', 'candle', campath(t, 22.0, 25.0, (1540, 860, 1.55), (1540, 855, 1.65)), draw=flo(t)))
    S.shot(25.0, 29.8, lambda lt, t: frame('table', 'candle', campath(t, 25.0, 29.0, (1150, 720, 1.05), (1200, 710, 1.1)), draw=tbl(t), fade=ramp(t, 29.2, 29.8)))
    return S

# ======================= SCENE 6 — home again =======================
EX6, FX6 = 1320, 1730
def s6():
    S = Scene('s6', 27.2); c = S.cues
    c.say('s6_01', 0.6); c.say('s6_02', 3.8); c.say('s6_03', 8.8); c.say('s6_04', 13.2); c.say('s6_05', 18.6); c.say('s6_06', 20.5)
    S.music += [(0.0, 12.4, 'lullaby'), (12.6, 18.4, 'race'), (18.6, 27.2, 'theme_soft')]
    S.fx(0.0, 'snore', 0.07); S.fx(4.0, 'snore', 0.07); S.fx(9.0, 'snore', 0.07)
    for k in range(7): S.fx(11.6+k*0.22, 'step', 0.08)
    S.fx(13.0, 'birds_on', 0.45); S.fx(18.7, 'drop', 0.4)
    for tt in (21.4, 23.6): S.fx(tt, 'chew', 0.45)
    eb = auto_blinks(621, 40, 3.2); fb = auto_blinks(622, 40, 3.0)
    def ex(t): return EX6 if t < 11.6 else lerp(EX6, 700, (t-11.6)/1.4)
    def flo(t):
        def _d(cr, L):
            cat_body(cr, dict(x=2720, y=F7_GY, s=0.9, f=-1, crouch=1, eye=0.0, tail=-0.2), t); zzz(cr, 2380, 650, t, 1.6)
            x = ex(t); P = M_('elia', x, F7_GY, 1, t, c, eb, s=TS)
            if t < 3.6: P['arms'] = [(1.5, 1.0), (1.4, 1.0)]; P['brow'] = 0.4; P['look'] = (0.8, -0.1)
            elif t < 8.6:
                P['look'] = (0.8, 0); P['brow'] = -0.2 if t < 6.0 else 0.4; P['hd'] = 0.12*math.sin(t*6)*pulse(t, 4.0, 5.4, 0.2)
                if t >= 6.0: P['arms'] = [(1.3+0.3*math.sin(t*3), 0.2), (0.3, -0.5)]; P['happy'] = t > 7.4
            else: P['hold'] = crumb_hold('bundle'); P['arms'] = [(2.3, 0.4), (0.3, -0.5)]
            if 8.8 <= t < 11.6: P['look'] = (0.8, 0); P['smile'] = 0.8
            if 10.6 <= t < 11.6: P['arms'] = [(2.3, 0.4), wave(t)]; P['happy'] = True
            if t >= 11.6: P['f'] = -1; mwalk(P, x/80); P['arms'][0] = (2.3, 0.4)
            if t < 8.6: world(cr, EX6-80, F7_GY, TS, lambda cr, h: crumb_hold('bundle')(cr, (30, -20)))
            mouse7(cr, P, t)
            Q_ = M_('fotis', FX6, F7_GY, -1, t, c, fb, s=TS, look=(0.8, 0))
            if 3.8 <= t < 8.6: Q_['brow'] = 0.3; Q_['look'] = (0.8, 0.1)
            if 8.8 <= t < 10.6: Q_['arms'] = [(1.8, 0.5), (1.7, 0.5)]; Q_['brow'] = 0.8; Q_['hd'] = 0.1   # shrug
            if t >= 10.6: Q_['arms'] = [wave(t), (0.3, -0.5)]; Q_['happy'] = True; Q_['look'] = (0.9, 0)
            mouse7(cr, Q_, t)
        return _d
    S.shot(0, 3.7, lambda lt, t: frame('floor', 'candle', campath(t, 0, 3.7, (1560, 860, 1.5), (1560, 855, 1.6)), draw=flo(t), fade=1-ramp(t, 0, 0.5)))
    S.shot(3.7, 8.7, lambda lt, t: frame('floor', 'candle', campath(t, 3.7, 8.7, (1430, 840, 1.8), (1430, 835, 1.95)), draw=flo(t)))
    S.shot(8.7, 13.0, lambda lt, t: frame('floor', 'candle', campath(t, 8.7, 13.0, (1600, 840, 1.45), (1450, 820, 1.35)), draw=flo(t), fade=ramp(t, 12.6, 13.0)))
    def road(t):
        def _d(cr, L):
            x = 2500-190*(t-13.0); P = M_('elia', x, road_y(x), -1, t, c, eb, s=SS); mwalk(P, x/(110*SS)); P['hold'] = crumb_hold('bundle'); P['arms'][0] = (2.3, 0.4)
            mouse7(cr, P, t)
        return _d
    S.shot(13.0, 16.4, lambda lt, t: frame('road', 'morning', campath(t, 13.0, 16.4, (2560, 1120, 1.5), (1980, 1120, 1.5), lambda k: clamp(k)), draw=road(t), fade=max(1-ramp(t, 13.0, 13.4), ramp(t, 16.0, 16.4))))
    def rx(t): return lerp(2700, 1300, clamp((t-16.4)/1.9)) if t < 20.3 else lerp(1300, 1560, clamp((t-20.3)/0.8))
    def home(t):
        def _d(cr, L):
            butterfly(cr, 2100+180*math.sin(t*0.5), 560+60*math.sin(t*1.3), t, 1.4)
            if t >= 18.7: world(cr, 1180, R_GY, RS, lambda cr, h: crumb_hold('bundle')(cr, (30, -20)))
            for k in range(9): seed(cr, R_TABLE-125+(k % 3)*28+(k//3)*10, R_TTOP-12-(k//3)*13, 2.2, 0.3*k)
            x = rx(t); P = M_('elia', x, R_GY, -1, t, c, eb, s=RS)
            if t < 18.3: mwalk(P, x/80); P['hold'] = crumb_hold('bundle'); P['arms'][0] = (2.3, 0.4)
            elif t < 18.7: P['hold'] = crumb_hold('bundle'); P['arms'] = [(2.3, 0.4), (0.3, -0.5)]
            elif t < 20.3:
                P['arms'] = [(2.9, 0.2), (2.8, 0.2)]; P['happy'] = True; P['f'] = 1; P['hd'] = -0.15
            elif t < 21.1: P['f'] = 1; mwalk(P, x/80)
            else:
                P['f'] = 1; P['hold'] = crumb_hold('seed'); P['arms'] = [(0.9, 1.5), (0.3, -0.5)]; P['chew'] = 1.0; P['look'] = (0.6, 0.2)
                P['happy'] = (t % 3.0) > 1.6
            mouse7(cr, P, t)
        return _d
    S.shot(16.4, 18.6, lambda lt, t: frame('roots', 'morning', campath(t, 16.4, 18.6, (1800, 760, 1.0), (1420, 780, 1.15)), draw=home(t), fade=1-ramp(t, 16.4, 16.8)))
    S.shot(18.6, 21.4, lambda lt, t: frame('roots', 'morning', campath(t, 18.6, 21.4, (1330, 790, 1.7), (1360, 785, 1.75)), draw=home(t)))
    S.shot(21.4, 27.2, lambda lt, t: frame('roots', 'morning', campath(t, 21.4, 26.4, (1620, 790, 1.5), (1500, 650, 0.95)), draw=home(t), fade=ramp(t, 26.6, 27.2)))
    return S
