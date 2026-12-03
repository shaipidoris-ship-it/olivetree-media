"""Episode 04 — The Ant and the Grasshopper."""
from kit import *
from chars4 import *
import bgs4
from bgs4 import F_GY, STONE, STONE_TOP, HILL, DOOR, door, NEST_GY, NEST_DOOR, STOVE, nest_lamps, stove_fire
import engine as _eng

def frame(loc, tod, cam, **kw):
    if cam[2] >= 1.4 and 'layers' not in kw: kw['layers'] = ('back', 'main')   # fg grass would hide the cast in close-ups
    return _eng.frame(loc, tod, cam, **kw)

LAMP = (1300, 902)
SUBTITLE = "The Ant and the Grasshopper"
def title_card4(cr, a, sub=SUBTITLE):
    cr.set_source_rgba(0.05, 0.05, 0.12, 1); cr.paint()
    cr.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_NORMAL); cr.set_font_size(96)
    txt = "Tales from the Olive Tree"; e = cr.text_extents(txt)
    cr.set_source_rgba(0.95, 0.88, 0.7, a); cr.move_to(W/2-e.x_advance/2, H/2+20); cr.show_text(txt)
    cr.set_font_size(40); cr.select_font_face("DejaVu Serif", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    e = cr.text_extents(sub)
    cr.set_source_rgba(0.95, 0.88, 0.7, a*0.8); cr.move_to(W/2-e.x_advance/2, H/2+100); cr.show_text(sub)
    cr.move_to(W/2-260, H/2-110); cr.curve_to(W/2-100, H/2-150, W/2+100, H/2-150, W/2+260, H/2-110); stroke(cr, (0.6, 0.65, 0.4, a), 4)
    for k in range(12):
        x = W/2-240+k*44; y = H/2-128-math.sin(k/11*math.pi)*28
        ell(cr, x, y-10*((-1)**k), 16, 6, 0.5*((-1)**k)); fill(cr, (0.55, 0.65, 0.38, a))

def lampdraw(cr, t, lit): lamp(cr, LAMP[0], LAMP[1], 1.7, lit, t)

TRAIL = F_GY+62          # ants walk along the front edge of the trail
TZ = dict(x=STONE[0]-10, y=STONE_TOP+2, s=1.0)   # Tzitzi on his stone
MS = 0.85                # Myrto's scale
HS = 0.62                # helper ants' scale
LOADS = [lambda cr, x, y: grain(cr, x, y, 1.15), lambda cr, x, y: seed(cr, x, y+8, 1.5),
         lambda cr, x, y: crumb(cr, x, y+6, 1.3), lambda cr, x, y: olive_big(cr, x, y, 0.9)]

def helpers(cr, t, x0, n=6, gap=125, f=1, loads=(0, 1, 2, 0, 3, 1), seed_=0, xmax=None, fade_door=False, speed=None):
    for k in range(n):
        x = x0-f*(k+1)*gap
        if xmax is not None and f*x > f*xmax: continue
        a = 1.0
        P = dict(x=x, y=TRAIL+(k % 2)*6, s=HS*(1+0.06*((k*7) % 3-1)), f=f, walk=x/52+k*0.3, col=HELPER_COLS[k % 4],
                 carry=LOADS[loads[k % len(loads)]], mouth=0, eye=blink_at(t, auto_blinks(900+k+seed_, 60)), smile=0.8)
        helper_ant(cr, P, t)

# ======================= SCENE 1 — Glafka opens =======================
def s1():
    S = Scene('s1', 31.5); c = S.cues
    c.say('s1_01', 9.0); c.say('s1_02', 14.6); c.say('s1_03', 19.2); c.say('s1_04', 27.0)
    S.music += [(0.0, 14.4, 'theme'), (19.0, 31.5, 'theme_soft')]
    S.fx(0.0, 'wind_soft_on', 0.6); S.fx(1.0, 'crickets_on', 0.5); S.fx(7.6, 'flint'); S.fx(8.0, 'flame'); S.fx(3.0, 'hoot', 0.35)
    S.fx(15.2, 'tune_far', 0.4)
    blinks = [8.4, 13.6, 18.9, 24.4, 28.6]
    def gl(t, **kw):
        P = dict(x=1100, y=905, s=2.4, eye=blink_at(t, blinks), mouth=c.mouth('GLAFKA', t), tilt=0.05*osc(t, 0.35))
        P.update(kw); return P
    def sh1(lt, t):
        cam = campath(lt, 0, 6, (1500, 1330, 1.05), (1500, 850, 0.82))
        def d(cr, L):
            fireflies(cr, t, 2, (900, 700, 2100, 1250), 14)
            snowflakes(cr, t, (0, 0, 2800, 1400), n=40, seed=3, k=0.5)
        return frame('olive', 'blue', cam, draw=d, fade=1-ramp(lt, 0, 1.5))
    S.shot(0, 6, sh1)
    def sh2(lt, t):
        cam = campath(lt, 0, 4.5, (1100, 650, 0.92), (1150, 700, 1.12))
        lit = ramp(t, 8.0, 8.5)
        def d(cr, L):
            if lit > 0: glow(cr, LAMP[0]+60, LAMP[1]-60, 700, (1, 0.7, 0.3), 0.35*lit)
            owl(cr, gl(t, look=(0.7, 0.4), tilt=0.12), t)
            lampdraw(cr, t, lit)
            if 7.5 <= t < 7.75:
                for k in range(8):
                    a = k*0.8; cr.move_to(LAMP[0]+40, LAMP[1]-50); cr.line_to(LAMP[0]+40+math.cos(a)*30, LAMP[1]-50+math.sin(a)*30); stroke(cr, (1, 0.9, 0.5, 1), 3)
        return frame('hollow', 'blue', cam, draw=d, extra_grade=(1, 0.6, 0.3, 0.06*lit))
    S.shot(6, 9.0, sh2)
    def sh3(lt, t):
        cam = campath(t, 9.0, 26.5, (1120, 680, 1.25), (1110, 640, 1.4))
        listen = pulse(t, 14.8, 19.0, 0.4)
        sw = lerp(0.7, 0.0, ramp(t, 9.0, 9.5))
        def d(cr, L):
            glow(cr, LAMP[0]+60, LAMP[1]-60, 700, (1, 0.7, 0.3), 0.35)
            P = gl(t, swivel=sw*0.5+0.35*listen, look=(sw+0.9*listen, -0.2*listen), tilt=0.05*osc(t, 0.35)+0.18*listen,
                   wings=(0, 0.6*pulse(t, 21.5, 24.5, 0.4)))
            if 23.0 <= t < 24.5: P['happy'] = True
            owl(cr, P, t)
            lampdraw(cr, t, 1)
            if listen > 0.05:   # a tiny tune drifts in from the grass outside
                note_float(cr, 1500, 1050, t, 14.8, seed=4, n=5)
        return frame('hollow', 'blue', cam, draw=d, extra_grade=(1, 0.6, 0.3, 0.06))
    S.shot(9.0, 26.5, sh3)
    def sh4(lt, t):
        cam = campath(t, 26.5, 28.0, (1110, 640, 1.4), (1110, 600, 1.8))
        if t > 29.4: cam = campath(t, 29.4, 31.4, cam, (LAMP[0]+61, LAMP[1]-50, 7.0), ease)
        laugh = pulse(t, 27.0, 28.0, 0.1)
        def d(cr, L):
            glow(cr, LAMP[0]+60, LAMP[1]-60, 700, (1, 0.7, 0.3), 0.35)
            P = gl(t, tilt=0.06*math.sin(t*30)*laugh, wings=(0.5*laugh, 0.5*laugh), y=905-8*laugh*abs(math.sin(t*20)))
            if 28.6 <= t < 29.2: P['wink'] = 1-math.sin(math.pi*(t-28.6)/0.6)
            if laugh > 0.3: P['happy'] = True
            owl(cr, P, t); lampdraw(cr, t, 1)
        return frame('hollow', 'blue', cam, draw=d, extra_grade=(1, 0.6, 0.3, 0.06), flash=ramp(t, 30.2, 31.5))
    S.shot(26.5, 31.5, sh4)
    return S

# ======================= SCENE 2 — summer: the song and the ant line =======================
AV = 72.0     # ant line speed px/s
def s2():
    S = Scene('s2', 22.0); c = S.cues
    c.say('s2_01', 1.6); c.say('s2_02', 5.6); c.say('s2_03', 13.4); c.say('s2_04', 16.2)
    S.music += [(0.0, 5.4, 'tzitzi_song'), (5.4, 13.2, 'march'), (13.2, 22.0, 'march')]
    S.fx(0.0, 'cicadas_on', 0.5); S.fx(0.0, 'birds_on', 0.5)
    for k in range(int(16/0.42)): S.fx(5.6+k*0.42, 'step', 0.18)
    tb = auto_blinks(201, 40, 3.2); mb = auto_blinks(202, 40, 3.0)
    def mx(t): return 150+AV*t
    def tz(t, **kw):
        playing = t < 18.5
        P = dict(TZ, f=1, play=1.0 if playing else 0.0, eye=blink_at(t, tb), mouth=c.mouth('TZITZI', t), smile=1.0,
                 look=(0.4, -0.2), hd=0.08*math.sin(t*2*math.pi*0.55))
        if 1.6 <= t < 4.8: P['happy'] = (t % 1.0) < 0.55
        if t >= 6.0: P['look'] = (0.9, 0.3)
        P.update(kw); return P
    def my(t, **kw):
        x = mx(t)
        P = dict(x=x, y=TRAIL, s=MS, f=1, walk=x/58, eye=blink_at(t, mb), mouth=c.mouth('MYRTO', t), smile=0.8,
                 carry=lambda cr, x, y: grain(cr, x, y, 1.45))
        if 13.4 <= t < 15.8: P['look'] = (-0.6, 0); P['f'] = 1
        P.update(kw); return P
    def scene(cr, t, show_tz=True):
        if show_tz: grasshopper(cr, tz(t), t)
        if show_tz and t < 18.5: note_float(cr, TZ['x']+60, TZ['y']-270, t, 0, seed=2, n=4)
        helpers(cr, t, mx(t), n=7, gap=118, seed_=2)
        ant(cr, my(t), t)
    S.shot(0, 5.4, lambda lt, t: frame('field', 'noon', campath(t, 0, 5.4, (760, 640, 1.15), (880, 760, 1.6)),
                                       draw=lambda cr, L: scene(cr, t), fade=1-ramp(t, 0, 0.7)))
    S.shot(5.4, 13.2, lambda lt, t: frame('field', 'noon', campath(t, 5.4, 13.2, (500, 760, 1.15), (1050, 760, 1.15)),
                                          draw=lambda cr, L: scene(cr, t)))
    S.shot(13.2, 16.0, lambda lt, t: frame('field', 'noon', (mx(t)-30, 860, 1.85), draw=lambda cr, L: scene(cr, t)))
    S.shot(16.0, 18.0, lambda lt, t: frame('field', 'noon', (mx(t)-380, 900, 1.7), draw=lambda cr, L: scene(cr, t)))
    S.shot(18.0, 22.0, lambda lt, t: frame('field', 'noon', campath(t, 18.0, 22.0, (1150, 800, 1.35), (1180, 800, 1.4)),
                                           draw=lambda cr, L: scene(cr, t)))
    return S

# ======================= SCENE 3 — the invitation =======================
MY_STOP = 1250
def s3():
    S = Scene('s3', 26.0); c = S.cues
    c.say('s3_01', 0.6); c.say('s3_02', 3.6); c.say('s3_03', 7.8); c.say('s3_04', 11.0); c.say('s3_05', 16.6); c.say('s3_06', 19.0)
    S.music += [(0.0, 3.4, 'theme_soft'), (3.4, 7.6, 'chelona'), (7.6, 10.8, 'tzitzi_song'), (10.8, 16.4, 'chelona'),
                (16.4, 19.0, 'tzitzi_song'), (19.0, 26.0, 'march')]
    S.fx(0.0, 'cicadas_on', 0.45); S.fx(0.0, 'birds_on', 0.4); S.fx(8.0, 'laugh_small', 0.6); S.fx(20.6, 'pop', 0.4)
    tb = auto_blinks(301, 40, 3.2); mb = auto_blinks(302, 40, 3.0)
    x_start = 150+AV*22.0   # where the line front was at the end of s2 (1734); Myrto stepped aside to talk
    def tz(t, **kw):
        P = dict(TZ, f=1, play=0.0, eye=blink_at(t, tb), mouth=c.mouth('TZITZI', t), smile=0.9, look=(0.8, 0.3))
        if t < 3.2: P['arms'] = [(math.pi-0.9+0.4*math.sin(t*8), 0.4), (1.9, -0.8)]; P['bz'] = True
        if 7.8 <= t < 10.6:
            P['happy'] = t < 8.8; P['arms'] = [(math.pi-0.6, -0.4), (2.0, -0.9)]; P['hop'] = 10*abs(math.sin(t*9))*pulse(t, 7.8, 8.8, 0.1)
        if 11.0 <= t < 16.2: P['look'] = (0.9, 0.4); P['smile'] = 0.6
        if t >= 16.6: P['play'] = 1.0; P['smile'] = 1.0
        if 16.6 <= t < 18.4: P['happy'] = (t % 0.8) < 0.45
        P.update(kw); return P
    def mxp(t):  # Myrto walks back to the stone, talks, then leaves toward the hill
        if t < 1.6: return lerp(1420, MY_STOP, ease(t/1.6))
        if t < 20.6: return MY_STOP
        return MY_STOP+AV*(t-20.6)
    def my(t, **kw):
        x = mxp(t); moving = t < 1.6 or t >= 20.6
        P = dict(x=x, y=TRAIL, s=MS, f=-1 if t < 20.6 else 1, walk=x/58 if moving else None, eye=blink_at(t, mb),
                 mouth=c.mouth('MYRTO', t), smile=0.8, look=(0.6, -0.6))
        if t >= 1.6: P['carry'] = None
        else: P['carry'] = lambda cr, x, y: grain(cr, x, y, 1.45)
        if t >= 20.2: P['carry'] = lambda cr, x, y: grain(cr, x, y, 1.45)
        if 3.6 <= t < 7.4: P['arms'] = [(0.9+0.2*math.sin(t*3), -0.9), (0.4, -0.5)]
        if 11.0 <= t < 16.2:
            P['brow'] = 0.4; P['smile'] = 0.3; P['arms'] = [(2.2+0.25*math.sin(t*2.4), -0.3), (0.4, -0.5)]
            if t < 13.0: P['look'] = (-0.6, -0.9)
        if 19.0 <= t < 20.4: P['smile'] = 0.5; P['brow'] = 0.2
        P.update(kw); return P
    def scene(cr, t):
        P = tz(t); grasshopper(cr, P, t)
        if P['play'] > 0: note_float(cr, TZ['x']+60, TZ['y']-270, t, 16.6, seed=5, n=4)
        helpers(cr, t, x_start+AV*t+260, n=7, gap=118, seed_=3, loads=(1, 0, 3, 2, 0, 1))
        if t >= 1.6 and t < 20.2: grain(cr, MY_STOP+150, TRAIL-30, 1.45)   # set down beside her
        ant(cr, my(t), t)
    two = (1060, 780, 1.45)
    S.shot(0, 3.4, lambda lt, t: frame('field', 'noon', campath(t, 0, 3.4, (1200, 780, 1.3), two), draw=lambda cr, L: scene(cr, t)))
    S.shot(3.4, 7.6, lambda lt, t: frame('field', 'noon', campath(t, 3.4, 7.6, (MY_STOP-20, 870, 1.9), (MY_STOP-20, 865, 2.0)), draw=lambda cr, L: scene(cr, t)))
    S.shot(7.6, 10.8, lambda lt, t: frame('field', 'noon', campath(t, 7.6, 10.8, (930, 760, 1.8), (930, 760, 1.9)), draw=lambda cr, L: scene(cr, t)))
    S.shot(10.8, 16.4, lambda lt, t: frame('field', 'noon', campath(t, 10.8, 16.4, (MY_STOP-60, 860, 1.75), two), draw=lambda cr, L: scene(cr, t)))
    S.shot(16.4, 19.0, lambda lt, t: frame('field', 'noon', (930, 770, 1.8), draw=lambda cr, L: scene(cr, t)))
    S.shot(19.0, 26.0, lambda lt, t: frame('field', 'noon', campath(t, 19.0, 26.0, two, (1700, 720, 1.05)), draw=lambda cr, L: scene(cr, t)))
    return S

# ======================= SCENE 4 — summer turns to autumn =======================
def s4():
    S = Scene('s4', 20.5); c = S.cues
    c.say('s4_01', 0.8); c.say('s4_02', 8.6); c.say('s4_03', 12.2); c.say('s4_04', 15.0)
    S.music += [(0.0, 8.4, 'march'), (8.4, 14.6, 'tzitzi_song'), (14.6, 20.5, 'snowfall')]
    S.fx(0.0, 'wind_soft_on', 0.5); S.fx(19.0, 'chime', 0.6)
    for k in range(int(8/0.42)): S.fx(0.3+k*0.42, 'step', 0.15)
    tb = auto_blinks(401, 40, 3.2)
    def line(cr, t):   # ants carrying food into the hill (they vanish into the open door)
        door(cr, 0.75, 'late')
        front = 2200+AV*1.2*t
        for k in range(9):
            x = front-k*118
            if x > DOOR[0]+10: continue
            a = clamp((DOOR[0]+10-x)/70)
            y = lerp(TRAIL-6, F_GY+2, ease((x-(DOOR[0]-380))/300))
            P = dict(x=x, y=y, s=HS, f=1, walk=x/52+k*0.3, col=HELPER_COLS[k % 4], carry=LOADS[(k*3) % 4], eye=1, smile=0.8)
            cr.push_group()
            if k == 4: P = dict(P, s=MS, col=ANT['body'], band=True, apron=True); ant(cr, P, t)
            else: helper_ant(cr, P, t)
            cr.pop_group_to_source(); cr.paint_with_alpha(a)
    def sh1(lt, t):
        cam = campath(t, 0, 8.4, (2200, 760, 1.25), (2700, 780, 1.3))
        def d(cr, L):
            line(cr, t); leaf_fall(cr, t, (1400, 100, 3600, 1300), n=26, seed=4)
        return frame('field_autumn', 'late', cam, draw=d, fade=1-ramp(t, 0, 0.6))
    S.shot(0, 8.4, sh1)
    def tzp(t, **kw):
        P = dict(TZ, f=1, play=1.0, eye=blink_at(t, tb), mouth=c.mouth('TZITZI', t), smile=1.0, look=(0.4, -0.2))
        if 12.2 <= t < 13.9: P['play'] = 0.0; P['arms'] = [(math.pi-0.5+0.4*math.sin(t*10), 0.3), (2.0, -0.9)]; P['happy'] = True
        P.update(kw); return P
    def sh2(lt, t):
        cam = campath(t, 8.4, 14.6, (1000, 720, 1.25), (920, 760, 1.75))
        def d(cr, L):
            P = tzp(t); grasshopper(cr, P, t)
            if P['play']: note_float(cr, TZ['x']+60, TZ['y']-270, t, 8.4, seed=6, n=4)
            leaf_fall(cr, t, (300, 100, 1700, 1300), n=18, seed=5)
        return frame('field_autumn', 'late', cam, draw=d)
    S.shot(8.4, 14.6, sh2)
    def sh3(lt, t):
        cam = campath(t, 14.6, 20.5, (930, 760, 1.6), (960, 700, 2.1))
        cool = ramp(t, 14.6, 16.5)
        def d(cr, L):
            sleepy = ramp(t, 14.6, 15.4)
            P = tzp(t, play=0.0, bz=True, arms=[(0.9, -0.7), (1.9, -0.9)], eye=lerp(1, 0.0, sleepy) if t < 18.2 else 1.0,
                    mouth=0.25+0.2*osc(t, 0.4) if t < 18.2 else 0.0, smile=0.4, look=(0.3, -0.9))
            if t >= 18.2: P['wide'] = 1.25; P['look'] = (0.2, -1.0)
            grasshopper(cr, P, t)
            if t < 18.2: zzz(cr, TZ['x']+70, TZ['y']-300, t, 0.8)
            # the first snowflake: drifts down and lands on his nose
            k = clamp((t-15.6)/2.6)
            if t >= 15.6:
                sx = lerp(1060, TZ['x']+52, ease(k))+math.sin(t*2.2)*30*(1-k); sy = lerp(420, TZ['y']-216, k)
                glow(cr, sx, sy, 26, (1, 1, 1), 0.5); ell(cr, sx, sy, 8, 8); fill(cr, (1, 1, 1, 1))
                for j in range(6):
                    a = j*math.pi/3+t; cr.move_to(sx, sy); cr.line_to(sx+math.cos(a)*14, sy+math.sin(a)*14)
                stroke(cr, (1, 1, 1, 0.9), 2.5)
        return frame('field_autumn', 'late', cam, draw=d, extra_grade=(0.6, 0.7, 0.95, 0.18*cool), fade=ramp(t, 19.8, 20.5))
    S.shot(14.6, 20.5, sh3)
    return S

# ======================= SCENE 5 — winter =======================
def s5():
    S = Scene('s5', 19.0); c = S.cues
    c.say('s5_01', 1.0); c.say('s5_02', 4.6); c.say('s5_03', 7.6); c.say('s5_04', 15.2)
    S.music += [(0.0, 7.4, 'snowfall'), (7.4, 14.0, 'chelona'), (17.0, 19.0, 'theme_soft')]
    S.fx(0.0, 'wind_soft_on', 0.9); S.fx(4.8, 'chatter', 0.5)
    for k, tt in enumerate((14.0, 14.35, 14.7)): S.fx(tt, 'knock', 0.9)
    S.fx(17.0, 'creak', 0.7)
    tb = auto_blinks(501, 40, 3.0)
    def hopx(t):  # grasshopper hops across the snow toward the hill
        if t < 7.4: return 1150+30*t
        if t < 9.4: return 1150+30*7.4
        n = clamp((t-9.4)/4.0); return lerp(1372, DOOR[0]-190, n)
    def hoph(t):
        if 9.4 <= t < 13.4: return 60*abs(math.sin(math.pi*(t-9.4)*1.25))
        return 0
    def tz(t, **kw):
        x = hopx(t); moving = t < 7.4
        P = dict(x=x, y=TRAIL-4, s=0.95, f=1, bz=False, hug=1.0, shiver=0.6, eye=blink_at(t, tb), mouth=c.mouth('TZITZI', t),
                 smile=-0.1, brow=-0.5, look=(0.4, 0.2), walk=x/70 if moving else None, wamp=0.6, hop=hoph(t))
        if t < 4.2: P['look'] = (-0.8+1.6*ramp(t, 1.2, 3.6), -0.5); P['wide'] = 1.15
        if 4.6 <= t < 7.0: P['chatter'] = True; P['shiver'] = 1.0; P['eye'] = min(P['eye'], 0.7)
        if 9.0 <= t < 9.6: P['wide'] = 1.25; P['brow'] = 0.6; P['smile'] = 0.3; P['look'] = (1, -0.3)
        if t >= 13.8:
            P['hug'] = 0.0; P['arms'] = [(math.pi-1.3+0.35*max(0, math.sin((t-14.0)*2*math.pi/0.35)) if t < 15.0 else 0.7, -0.6 if t < 15.0 else -0.9), (0.4, -0.7)]
            P['look'] = (1, 0); P['brow'] = 0.0; P['shiver'] = 0.4
        P.update(kw); return P
    def smoke(cr, t):
        for j in range(6):
            ph = (t*0.25+j/6) % 1
            ell(cr, HILL[0]+40+math.sin(ph*5+j)*20, HILL[1]-340-ph*260, 16+ph*36, 12+ph*24); fill(cr, (0.95, 0.95, 0.98, 0.45*(1-ph)))
    def d(t):
        def _d(cr, L):
            smoke(cr, t)
            op = ramp(t, 17.0, 17.8)
            door(cr, op, 'winter')
            if op > 0.3:
                ant(cr, dict(x=DOOR[0]-10, y=F_GY+2, s=MS, f=-1, eye=1, look=(-1, -0.4), wide=1.2, smile=0.2, apron=True), t)
            grasshopper(cr, tz(t), t)
            snowflakes(cr, t, (0, 0, 3600, 1300), n=120, seed=8)
        return _d
    S.shot(0, 4.4, lambda lt, t: frame('field_winter', 'winter', campath(t, 0, 4.4, (1000, 650, 1.0), (1250, 780, 1.35)), draw=d(t), fade=1-ramp(t, 0, 0.8)))
    S.shot(4.4, 7.4, lambda lt, t: frame('field_winter', 'winter', (hopx(t)+20, 830, 2.0), draw=d(t)))
    S.shot(7.4, 13.6, lambda lt, t: frame('field_winter', 'winter', campath(t, 7.4, 13.6, (1700, 720, 1.0), (2700, 760, 1.2)), draw=d(t)))
    S.shot(13.6, 19.0, lambda lt, t: frame('field_winter', 'winter', campath(t, 13.6, 19.0, (2840, 840, 1.6), (2860, 850, 1.7)), draw=d(t)))
    return S

# ======================= SCENE 6 — inside the ant home =======================
def s6():
    S = Scene('s6', 30.0); c = S.cues
    c.say('s6_01', 0.5); c.say('s6_02', 2.9); c.say('s6_03', 6.7); c.say('s6_04', 9.9)
    c.say('s6_05', 15.6); c.say('s6_06', 18.6); c.say('s6_07', 21.6)
    S.music += [(0.0, 9.6, 'theme_soft'), (9.6, 14.6, 'lullaby'), (14.6, 21.4, 'theme_soft'), (22.2, 30.0, 'village_dance')]
    S.fx(0.0, 'wind_soft_on', 0.6); S.fx(14.6, 'fire_on', 0.6); S.fx(21.6, 'clap', 0.4)
    tb = auto_blinks(601, 40, 3.0); mb = auto_blinks(602, 40, 3.2)
    def door_scene(t):
        def _d(cr, L):
            door(cr, 1.0, 'winter')
            M = dict(x=DOOR[0]-10, y=F_GY+2, s=MS, f=-1, eye=blink_at(t, mb), mouth=c.mouth('MYRTO', t), smile=0.6, look=(-1, -0.4), apron=True)
            if t < 2.6: M['wide'] = 1.2; M['brow'] = 0.7
            if 6.7 <= t < 9.6: M['brow'] = 0.5; M['smile'] = 0.2; M['look'] = (-0.6, 0.4)
            if t >= 9.9: M['smile'] = 1.0; M['arms'] = [(math.pi-0.9+0.3*math.sin(t*4), 0.6), (0.5, -0.5)]
            ant(cr, M, t)
            T_ = dict(x=DOOR[0]-190, y=TRAIL-4, s=0.95, f=1, bz=False, hug=1.0, shiver=0.5, eye=blink_at(t, tb), mouth=c.mouth('TZITZI', t),
                      smile=-0.2, brow=-0.6, look=(1, -0.2))
            if 2.9 <= t < 6.4: T_['look'] = (0.6, 0.8); T_['eye'] = min(T_['eye'], 0.75)
            if t >= 11.5: T_['smile'] = 0.6; T_['brow'] = 0.4; T_['shiver'] = 0.2; T_['look'] = (1, -0.3)
            grasshopper(cr, T_, t)
            snowflakes(cr, t, (2000, 300, 3600, 1300), n=60, seed=8)
        return _d
    S.shot(0, 6.6, lambda lt, t: frame('field_winter', 'winter', campath(t, 0, 6.6, (2860, 850, 1.7), (2830, 850, 1.75)), draw=door_scene(t)))
    S.shot(6.6, 14.6, lambda lt, t: frame('field_winter', 'winter', campath(t, 6.6, 14.6, (2900, 870, 2.0), (2860, 860, 1.65)), draw=door_scene(t),
                                          fade=ramp(t, 14.0, 14.6)))
    # inside: Tzitzi warming by the stove, ants gather round
    RING = [(1000, 0), (1130, 1), (1680, 2), (1800, 3)]
    def inside(t):
        def _d(cr, L):
            nest_lamps(cr, t); stove_fire(cr, t)
            dance = ramp(t, 22.2, 22.8)
            T_ = dict(x=1300, y=NEST_GY+40, s=1.0, f=1, eye=blink_at(t, tb), mouth=c.mouth('TZITZI', t), smile=0.9, look=(1, 0.1),
                      play=0.0, bz=t >= 21.0, hug=0.0 if t >= 16.0 else 0.6)
            if t < 21.0: T_['arms'] = [(0.5, -0.8), (0.3, -0.6)] if t >= 16.0 else None
            if t >= 22.2: T_['play'] = 1.0; T_['happy'] = (t % 1.0) < 0.5; T_['look'] = (0.3, -0.2)
            if T_.get('arms') is None: T_.pop('arms', None)
            for k, (x0, ci) in enumerate(RING):
                hop = 22*abs(math.sin(t*math.pi*2.0+k))*dance
                x = x0+40*math.sin(t*1.6+k)*dance
                cheer = 21.6 <= t < 22.6
                P = dict(x=x, y=NEST_GY+60+(k % 2)*10, s=0.7, f=1 if x < 1300 else -1, col=HELPER_COLS[ci], hop=hop+14*cheer,
                         eye=blink_at(t, auto_blinks(610+k, 40)), smile=1.0, look=(0.2, -0.3), mouth=c.mouth('ANTS', t))
                if dance > 0 or cheer: P['arms'] = [(math.pi-0.5+0.3*math.sin(t*8+k), 0.3), (math.pi-0.2, -0.3)]
                helper_ant(cr, P, t)
            grasshopper(cr, T_, t)
            if T_['play']: note_float(cr, 1360, NEST_GY-260, t, 22.2, seed=9, n=5)
            M = dict(x=1520 if t < 22.2 else 1520+60*math.sin(t*1.6), y=NEST_GY+64, s=MS, f=-1, eye=blink_at(t, mb), mouth=c.mouth('MYRTO', t), smile=0.9,
                     look=(-1, -0.4), apron=True, hop=22*abs(math.sin(t*math.pi*2.0+2))*dance)
            if 18.6 <= t < 21.2: M['arms'] = [(1.6+0.2*math.sin(t*3), -0.8), (0.4, -0.5)]
            if dance > 0: M['arms'] = [(math.pi-0.5+0.3*math.sin(t*8), 0.3), (math.pi-0.2, -0.3)]; M['happy'] = True
            ant(cr, M, t)
        return _d
    S.shot(14.6, 21.4, lambda lt, t: frame('nest', 'noon', campath(t, 14.6, 21.4, (1400, 780, 1.6), (1420, 820, 1.75)), draw=inside(t),
                                           extra_grade=(1, 0.65, 0.3, 0.08), fade=1-ramp(t, 14.6, 15.2)))
    S.shot(21.4, 30.0, lambda lt, t: frame('nest', 'noon', campath(t, 21.4, 30.0, (1350, 800, 1.45), (1300, 640, 0.95)), draw=inside(t),
                                           extra_grade=(1, 0.65, 0.3, 0.08), fade=ramp(t, 29.3, 30.0)))
    return S

# ======================= SCENE 7 — next summer, and goodnight =======================
def s7():
    S = Scene('s7', 28.7); c = S.cues
    c.say('s7_01', 0.8); c.say('s7_02', 9.9); c.say('s7_03', 13.0); c.say('s7_04', 20.4)
    S.music += [(0.0, 12.0, 'march'), (12.2, 22.6, 'lullaby'), (23.6, 28.7, 'theme')]
    S.fx(0.0, 'cicadas_on', 0.4); S.fx(0.0, 'birds_on', 0.4); S.fx(12.2, 'crickets_on'); S.fx(23.2, 'puff')
    for k in range(int(11.6/0.42)): S.fx(0.2+k*0.42, 'step', 0.15)
    gb = auto_blinks(701, 30, 3.5); tb = auto_blinks(702, 30, 3.0)
    def sh1(lt, t):
        front = 700+AV*t
        cam = campath(t, 0, 12.0, (1000, 760, 1.2), (1500, 800, 1.45))
        def d(cr, L):
            helpers(cr, t, front+640, n=3, gap=118, seed_=7, loads=(0, 3, 1))
            ant(cr, dict(x=front+160, y=TRAIL, s=MS, f=1, walk=(front+160)/58, eye=1, smile=1.0, look=(-0.8, -0.4),
                         carry=lambda cr, x, y: grain(cr, x, y, 1.45)), t)
            x = front-20
            T_ = dict(x=x, y=TRAIL-2, s=0.85, f=1, walk=x/70, wamp=0.8, eye=blink_at(t, tb), mouth=c.mouth('TZITZI', t), smile=1.0,
                      carry=lambda cr, x, y: grain(cr, x, y, 1.6), look=(0.6, -0.1))
            if 9.9 <= t < 11.8: T_['happy'] = (t % 0.7) < 0.4
            grasshopper(cr, T_, t)
            helpers(cr, t, front-130, n=4, gap=118, seed_=8, loads=(2, 0, 1, 3))
        return frame('field', 'noon', cam, draw=d, fade=max(1-ramp(t, 0, 0.6), ramp(t, 11.5, 12.2)))
    S.shot(0, 12.2, sh1)
    def sh2(lt, t):
        cam = campath(t, 12.2, 19.6, (1110, 690, 1.25), (1100, 620, 1.6))
        blow = pulse(t, 23.1, 23.9, 0.15); out = t >= 23.8
        gest = pulse(t, 14.8, 18.6, 0.4)
        def d(cr, L):
            if not out: glow(cr, LAMP[0]+60, LAMP[1]-60, 700, (1, 0.7, 0.3), 0.35)
            P = dict(x=1100, y=905, s=2.4, eye=blink_at(t, gb), mouth=max(c.mouth('GLAFKA', t), 0.6*blow), tilt=0.05*osc(t, 0.35)+0.25*blow,
                     wings=(0.0, 0.9*gest), look=(0.6*blow, 0.3*blow))
            if 22.0 <= t < 22.6: P['wink'] = 1-math.sin(math.pi*(t-22.0)/0.6)
            owl(cr, P, t)
            if not out: lamp(cr, LAMP[0], LAMP[1], 1.7, 1-0.6*ramp(t, 23.3, 23.8), t)
            else:
                lamp(cr, LAMP[0], LAMP[1], 1.7, 0, t)
                k = clamp((t-23.8)/1.2)
                for j in range(6):
                    ell(cr, LAMP[0]+62+math.sin(j+t*2)*10*k, LAMP[1]-60-j*18-k*60, 6+j*2, 4+j, 0); fill(cr, (0.8, 0.8, 0.85, 0.35*(1-k)))
        return frame('hollow', 'night', cam, draw=d, extra_grade=(0, 0, 0.05, 0.55*ramp(t, 23.8, 24.1)), fade=max(1-ramp(t, 12.2, 12.8), ramp(t, 23.9, 24.4)))
    S.shot(12.2, 24.4, sh2)
    def sh3(lt, t):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
        title_card4(cr, ramp(lt, 0.2, 1.2)*(1-ramp(lt, 3.4, 4.2)))
        return s
    S.shot(24.4, 28.7, sh3)
    return S
