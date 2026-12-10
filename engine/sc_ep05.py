"""Episode 05 — The Fox and the Crow."""
from kit import *
from chars5 import *
import bgs2
import engine as _eng

def frame(loc, tod, cam, **kw):
    if cam[2] >= 1.4 and 'layers' not in kw: kw['layers'] = ('back', 'main')   # fg grass would hide the cast in close-ups
    return _eng.frame(loc, tod, cam, **kw)

LAMP = (1300, 902)
SUBTITLE = "The Fox and the Crow"
def title_card5(cr, a, sub=SUBTITLE):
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

GY = 980                 # where the fox stands in the grove
PERCH = (1533, 582)      # Kora's spot on the low branch of the second olive tree
FX = 1840                # Alepou's spot below the branch
FS = 0.8                 # fox scale
KS = 1.0                 # crow scale
GROUND_K = (1000, 975)   # where Kora finds the cheese

def fox_walk_legs(ph, amp=1.0):
    a = 2*math.pi*ph
    return [(0.38*amp*math.sin(a), -0.5*amp*max(0, math.sin(a+1.2))), (0.38*amp*math.sin(a+math.pi), -0.5*amp*max(0, math.sin(a+math.pi+1.2)))]

def kora_mouth(c, t):  # open beak only on real speech; closed-beak hum bob for the "mm" lines
    return c.mouth('KORA', t), c.mouth('KORAMM', t)

def beak_tip(P):
    """World position of the beak tip area (where the cheese sits) for a perched crow."""
    s = P.get('s', 1.0); f = P.get('f', 1)
    return (P['x']+f*s*(40+50), P['y']-s*(116-12))

def caw_lines(cr, x, y, t, k, f=1):
    for j in range(3):
        r = 40+j*34+(t*120 % 34)
        cr.new_path(); cr.arc(x, y, r, -0.6 if f > 0 else math.pi-0.6, 0.6 if f > 0 else math.pi+0.6)
        stroke(cr, (1, 1, 1, 0.85*k*(1-j/3)), 6-j)

def sparkle(cr, x, y, t, k, seed=1):
    r = random.Random(seed)
    for j in range(5):
        a = r.uniform(0, 2*math.pi); d = r.uniform(30, 90); ph = (t*1.5+j/5) % 1
        sx, sy = x+math.cos(a)*d, y+math.sin(a)*d; sz = 10*math.sin(math.pi*ph)*k
        cr.move_to(sx-sz, sy); cr.line_to(sx+sz, sy); cr.move_to(sx, sy-sz); cr.line_to(sx, sy+sz); stroke(cr, (1, 0.97, 0.75, 0.9*k), 3)

# ======================= SCENE 1 — Glafka opens =======================
def s1():
    S = Scene('s1', 29.6); c = S.cues
    c.say('s1_01', 9.0); c.say('s1_02', 14.3); c.say('s1_03', 19.0); c.say('s1_04', 25.0)
    S.music += [(0.0, 14.0, 'theme'), (18.8, 29.6, 'theme_soft')]
    S.fx(0.0, 'wind_soft_on', 0.5); S.fx(1.0, 'crickets_on', 0.5); S.fx(7.6, 'flint'); S.fx(8.0, 'flame'); S.fx(3.0, 'hoot', 0.35)
    blinks = [8.4, 13.2, 18.4, 23.6, 27.9]
    def gl(t, **kw):
        P = dict(x=1100, y=905, s=2.4, eye=blink_at(t, blinks), mouth=c.mouth('GLAFKA', t), tilt=0.05*osc(t, 0.35))
        P.update(kw); return P
    def sh1(lt, t):
        cam = campath(lt, 0, 6, (1500, 1330, 1.05), (1500, 850, 0.82))
        def d(cr, L): fireflies(cr, t, 2, (900, 700, 2100, 1250), 14)
        return frame('olive', 'blue', cam, draw=d, fade=1-ramp(lt, 0, 1.5))
    S.shot(0, 6, sh1)
    def sh2(lt, t):
        cam = campath(lt, 0, 3.0, (1100, 650, 0.92), (1150, 700, 1.12))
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
        cam = campath(t, 9.0, 24.6, (1120, 680, 1.25), (1110, 640, 1.4))
        sw = lerp(0.7, 0.0, ramp(t, 9.0, 9.5))
        nice = pulse(t, 14.3, 18.8, 0.4)          # "something really nice" — a happy little shimmy
        def d(cr, L):
            glow(cr, LAMP[0]+60, LAMP[1]-60, 700, (1, 0.7, 0.3), 0.35)
            P = gl(t, swivel=sw*0.5, look=(sw, 0), tilt=0.05*osc(t, 0.35)+0.12*nice*math.sin(t*2.5),
                   wings=(0.35*nice, 0.35*nice))
            if 16.6 <= t < 18.4: P['happy'] = True
            if 21.6 <= t < 24.3: P['look'] = (0.6, -0.3)
            owl(cr, P, t)
            lampdraw(cr, t, 1)
        return frame('hollow', 'blue', cam, draw=d, extra_grade=(1, 0.6, 0.3, 0.06))
    S.shot(9.0, 24.6, sh3)
    def sh4(lt, t):
        cam = campath(t, 24.6, 26.0, (1110, 640, 1.4), (1110, 600, 1.8))
        if t > 27.6: cam = campath(t, 27.6, 29.5, cam, (LAMP[0]+61, LAMP[1]-50, 7.0), ease)
        laugh = pulse(t, 25.0, 26.0, 0.1)
        def d(cr, L):
            glow(cr, LAMP[0]+60, LAMP[1]-60, 700, (1, 0.7, 0.3), 0.35)
            P = gl(t, tilt=0.06*math.sin(t*30)*laugh, wings=(0.5*laugh, 0.5*laugh), y=905-8*laugh*abs(math.sin(t*20)))
            if 26.8 <= t < 27.4: P['wink'] = 1-math.sin(math.pi*(t-26.8)/0.6)
            if laugh > 0.3: P['happy'] = True
            owl(cr, P, t); lampdraw(cr, t, 1)
        return frame('hollow', 'blue', cam, draw=d, extra_grade=(1, 0.6, 0.3, 0.06), flash=ramp(t, 28.2, 29.6))
    S.shot(24.6, 29.6, sh4)
    return S

# ======================= SCENE 2 — Kora and the cheese =======================
def s2():
    S = Scene('s2', 15.0); c = S.cues
    c.say('s2_01', 1.0); c.say('s2_02', 6.8); c.say('s2_03', 8.4); c.say('s2_04', 12.4)
    S.music += [(0.0, 8.2, 'lagos_soft'), (8.2, 15.0, 'theme_soft')]
    S.fx(0.0, 'birds_on', 0.5); S.fx(8.6, 'flutter', 0.35); S.fx(9.4, 'flutter', 0.3); S.fx(10.2, 'flutter', 0.25); S.fx(10.9, 'tap', 0.5)
    kb = auto_blinks(201, 40, 3.0)
    T0, T1 = 8.6, 10.9
    def kpos(t):
        if t < T0: return GROUND_K[0], GROUND_K[1], 0.0
        if t < T1:
            k = eio((t-T0)/(T1-T0)); x = lerp(GROUND_K[0], PERCH[0], k); y = lerp(GROUND_K[1], PERCH[1], k)-220*math.sin(math.pi*k)
            return x, y, 1.0
        return PERCH[0], PERCH[1], 0.0
    def kora(t):
        x, y, fly = kpos(t); sp, mm = kora_mouth(c, t)
        P = dict(x=x, y=y, s=KS, f=1, cheese=True, eye=blink_at(t, kb), hum=mm, look=(0.3, 0.1))
        if t < T0:   # little happy hops beside the basket
            P['hop'] = 14*abs(math.sin(t*math.pi*1.6))*pulse(t, 1.2, 6.4, 0.2)
            P['tilt'] = 0.1*math.sin(t*1.3)
            if 6.8 <= t < 8.0: P['happy'] = True; P['puff'] = 0.3*pulse(t, 6.8, 8.0, 0.2); P['hop'] = 6*abs(math.sin(t*12))
        if fly:
            P['fly'] = 1; P['flap'] = 0.5+0.5*math.sin(t*16); P['lean'] = -0.25
        if t >= T1:
            P['hop'] = 10*(1-ramp(t, T1, T1+0.4))
            if 12.4 <= t < 13.8: P['happy'] = True; P['puff'] = 0.35*pulse(t, 12.4, 13.8, 0.2); P['tilt'] = -0.12
        return P
    def d(t):
        def _d(cr, L):
            P = kora(t); crow(cr, P, t)
            if 1.0 <= t < 6.5 and t >= 4.2: sparkle(cr, beak_tip(P)[0]-10, beak_tip(P)[1], t, pulse(t, 4.2, 6.5, 0.3))
        return _d
    S.shot(0, 8.4, lambda lt, t: frame('grove', 'morning', campath(t, 0, 8.4, (1020, 870, 2.15), (1010, 880, 2.45)), draw=d(t), fade=1-ramp(t, 0, 0.7)))
    S.shot(8.4, 15.0, lambda lt, t: frame('grove', 'morning', campath(t, 8.4, 12.0, (1200, 760, 1.2), (1500, 560, 1.65)), draw=d(t)))
    return S

# ======================= SCENE 3 — the fox smells breakfast =======================
def s3():
    S = Scene('s3', 19.4); c = S.cues
    c.say('s3_01', 0.6); c.say('s3_02', 4.6); c.say('s3_03', 7.6); c.say('s3_04', 12.8)
    S.music += [(0.0, 7.4, 'tension_soft'), (7.6, 12.4, 'chelona'), (12.6, 19.4, 'tension_soft')]
    S.fx(0.0, 'birds_on', 0.4)
    for k in range(int(4.4/0.36)): S.fx(0.3+k*0.36, 'step', 0.15)
    for tt in (4.7, 5.0, 5.3, 6.3, 6.6): S.fx(tt, 'snort', 0.25)
    S.fx(17.0, 'chime', 0.5)
    fb = auto_blinks(301, 40, 3.2); kb = auto_blinks(302, 40, 3.0)
    def fxp(t):
        if t < 4.4: return lerp(2700, FX, ease(t/4.4) if t > 3.6 else (t/4.4)*0.92+0.08*ease(t/4.4))
        return FX
    def fox(t):
        x = fxp(t); walking = t < 4.4
        P = dict(x=x, y=GY, s=FS, f=-1, reed=False, eye=blink_at(t, fb), mouth=c.mouth('ALEPOU', t), smile=0.7, look=(0.4, 0))
        if walking: P['legs'] = fox_walk_legs(x/150); P['lean'] = 0.08
        if 4.6 <= t < 7.4:   # sniff the air: nose up and side to side
            P['hd'] = -0.25+0.1*math.sin(t*9); P['eye'] = min(P['eye'], 0.25); P['smile'] = 1.0
        if 7.4 <= t < 12.6:
            P['hd'] = -0.38; P['look'] = (0.6, -0.9); P['wide'] = 1.15 if t < 8.6 else 1.0; P['earl'] = -0.5
            P['arms'] = [(1.2+0.25*math.sin(t*5), -1.4), (0.3, -0.5)] if 9.0 <= t < 12.0 else P.get('arms', [(0.2, -0.4), (0.1, -0.3)])
            if t >= 10.4: P['smile'] = 1.0; P['tail'] = 0.25*math.sin(t*6)
        if 12.6 <= t:
            P['hd'] = 0.05; P['look'] = (-0.5, -0.4); P['brow'] = 0.4
            P['arms'] = [(2.4, -2.2), (0.3, -0.5)]   # paw to chin, thinking
            P['tilt'] = 0
            if t >= 16.6:
                P['brow'] = 1.0; P['arms'] = [(math.pi-0.4, 0.2), (0.3, -0.5)]; P['earl'] = -0.8; P['smile'] = 1.0
                P['look'] = (0.6, -0.9); P['hd'] = -0.3
                if t >= 18.0: P['happy'] = True
        return P
    def kora(t):
        _, mm = kora_mouth(c, t)
        P = dict(x=PERCH[0], y=PERCH[1], s=KS, f=1, cheese=True, eye=blink_at(t, kb), hum=mm, look=(0.2, 0.0))
        P['tilt'] = 0.08*math.sin(t*0.9)
        return P
    def d(t):
        def _d(cr, L):
            crow(cr, kora(t), t); fox5(cr, fox(t), t)
            if t >= 16.6:   # the idea!
                k = pulse(t, 16.6, 19.2, 0.25); x, y = fxp(t)-40, GY-FS*420
                glow(cr, x, y, 70, (1, 0.95, 0.5), 0.6*k); sparkle(cr, x, y, t, k, 7)
        return _d
    S.shot(0, 4.4, lambda lt, t: frame('grove', 'morning', campath(t, 0, 4.4, (2250, 720, 1.05), (1950, 740, 1.15)), draw=d(t), fade=1-ramp(t, 0, 0.5)))
    S.shot(4.4, 7.4, lambda lt, t: frame('grove', 'morning', campath(t, 4.4, 7.4, (FX, 900, 1.8), (FX-10, 900, 1.9)), draw=d(t)))
    S.shot(7.4, 9.4, lambda lt, t: frame('grove', 'morning', campath(t, 7.4, 9.4, (1640, 640, 1.6), (1580, 540, 1.95)), draw=d(t)))
    S.shot(9.4, 19.4, lambda lt, t: frame('grove', 'morning', campath(t, 9.4, 19.4, (1700, 730, 1.3), (1790, 790, 1.55)), draw=d(t)))
    return S

# ======================= SCENE 4 — sweet words =======================
def s4():
    S = Scene('s4', 31.2); c = S.cues
    c.say('s4_01', 0.5); c.say('s4_02', 4.8); c.say('s4_03', 6.0); c.say('s4_04', 11.3)
    c.say('s4_05', 12.8); c.say('s4_06', 18.2); c.say('s4_07', 24.4)
    S.music += [(0.0, 12.4, 'lagos_soft'), (12.6, 23.6, 'chelona'), (24.4, 31.2, 'tension_soft')]
    S.fx(0.0, 'birds_on', 0.35); S.fx(11.3, 'flutter', 0.4); S.fx(26.0, 'flutter', 0.2)
    fb = auto_blinks(401, 40, 3.2); kb = auto_blinks(402, 40, 3.0)
    def fox(t):
        P = dict(x=FX, y=GY, s=FS, f=-1, reed=False, eye=blink_at(t, fb), mouth=c.mouth('ALEPOU', t), smile=1.0,
                 look=(0.6, -0.9), hd=-0.3, brow=0.6)
        if 0.5 <= t < 2.6:   # a grand bow
            b = pulse(t, 0.5, 2.6, 0.5); P['lean'] = 0.35*b; P['hd'] = -0.3+0.3*b; P['arms'] = [(1.0+0.8*b, -0.4), (0.2, -0.3)]
        if 6.0 <= t < 11.0:
            P['arms'] = [(1.4+0.5*math.sin(t*2.2), -1.0+0.3*math.sin(t*3)), (0.3, -0.5)]
        if 12.8 <= t < 17.8:
            P['arms'] = [(2.2, -0.6), (1.6, -0.4)]; P['hd'] = -0.36; P['eye'] = min(P['eye'], 0.6 if t > 14.5 else 1)
        if 18.2 <= t < 24.0:
            P['arms'] = [(1.2+1.4*ramp(t, 21.0, 22.0), -0.3), (0.3, -0.5)]; P['tail'] = 0.2*math.sin(t*4)
            if t >= 21.6: P['happy'] = True
        if t >= 24.4:   # quietly watching, getting ready...
            P['arms'] = [(0.6, -1.6), (0.5, -1.5)]; P['smile'] = 0.9; P['look'] = (0.7, -1.0); P['tail'] = 0.3*math.sin(t*7)*ramp(t, 28.0, 29.0)
        return P
    def kora(t):
        sp, mm = kora_mouth(c, t)
        P = dict(x=PERCH[0], y=PERCH[1], s=KS, f=1, cheese=True, eye=blink_at(t, kb), hum=mm, look=(0.6, 0.7))
        if t < 4.6: P['look'] = (0.2, 0.0)
        if 4.8 <= t < 6.0: P['tilt'] = 0.25; P['wide'] = 1.15
        if 6.0 <= t < 11.0: P['tilt'] = 0.15; P['look'] = (0.7, 0.8)
        if 11.0 <= t < 12.6:   # preens
            P['happy'] = True; P['puff'] = 0.4*pulse(t, 11.0, 12.6, 0.3); P['wing'] = 0.5*pulse(t, 11.0, 12.6, 0.3); P['tilt'] = -0.15
        if 12.8 <= t < 24.0:
            P['puff'] = 0.2*ramp(t, 14.0, 15.0)+0.15*ramp(t, 20.0, 21.5); P['tilt'] = -0.08; P['eye'] = min(P['eye'], 0.75)
            if t >= 21.8: P['happy'] = True
        if t >= 24.4:
            P['puff'] = lerp(0.35, 1.0, ramp(t, 25.6, 26.6)); P['tilt'] = lerp(-0.08, -0.5, ramp(t, 26.8, 27.8))
            P['look'] = (0.4, -0.6); P['eye'] = min(P['eye'], 0.6); P['legs_tuck'] = 0
            P['mouth'] = 0.0; P['cheese'] = True
            # beak opens wide, wide... (cheese still balanced on the lower beak, for now)
            P['beakopen'] = ramp(t, 28.6, 30.2)
        return P
    def d(t):
        def _d(cr, L):
            K = kora(t); bo = K.pop('beakopen', 0.0)
            if bo > 0:
                K['mouth'] = bo*0.9; K['cheese'] = False
                crow(cr, K, t)
                # cheese now wobbles on the tip of the lower beak
                tx, ty = beak_tip(K); cheese(cr, tx-6+12*bo, ty+10+26*bo, 1.35, 0.2+0.4*bo+0.08*math.sin(t*14)*bo)
            else:
                crow(cr, K, t)
                if 11.0 <= t < 12.6 or 21.8 <= t < 24.0: sparkle(cr, PERCH[0]-10, PERCH[1]-80, t, 1.0, 3)
            fox5(cr, fox(t), t)
        return _d
    two = (1690, 760, 1.3)
    S.shot(0, 4.6, lambda lt, t: frame('grove', 'morning', campath(t, 0, 4.6, (1760, 800, 1.55), two), draw=d(t)))
    S.shot(4.6, 6.0, lambda lt, t: frame('grove', 'morning', (PERCH[0]+40, PERCH[1]-60, 2.1), draw=d(t)))
    S.shot(6.0, 11.0, lambda lt, t: frame('grove', 'morning', campath(t, 6.0, 11.0, (FX-30, 900, 1.8), (FX-30, 900, 1.88)), draw=d(t)))
    S.shot(11.0, 12.8, lambda lt, t: frame('grove', 'morning', (PERCH[0]+40, PERCH[1]-60, 2.0), draw=d(t)))
    S.shot(12.8, 18.0, lambda lt, t: frame('grove', 'morning', campath(t, 12.8, 18.0, two, (1700, 740, 1.4)), draw=d(t)))
    S.shot(18.0, 24.4, lambda lt, t: frame('grove', 'morning', campath(t, 18.0, 24.4, (1720, 720, 1.45), (1760, 735, 1.58)), draw=d(t)))
    S.shot(24.4, 31.2, lambda lt, t: frame('grove', 'morning', campath(t, 24.4, 30.6, (1650, 620, 1.5), (PERCH[0]+60, PERCH[1]-80, 2.4)), draw=d(t)))
    return S

# ======================= SCENE 5 — the song =======================
def s5():
    S = Scene('s5', 14.4); c = S.cues
    c.say('s5_01', 0.3); c.say('s5_02', 1.8); c.say('s5_03', 3.4); c.say('s5_04', 5.4); c.say('s5_05', 7.1)
    S.music += [(1.6, 3.2, 'sting'), (3.3, 7.0, 'lagos_soft'), (7.0, 14.4, 'tension_soft')]
    S.fx(0.0, 'birds_on', 0.35); S.fx(0.3, 'flutter', 0.7); S.fx(3.05, 'catch', 0.4); S.fx(5.4, 'flutter', 0.8)
    for k in range(int(3.2/0.3)): S.fx(11.2+k*0.3, 'step', 0.15)
    fb = auto_blinks(501, 40, 3.2); kb = auto_blinks(502, 40, 3.0)
    TD0, TD1 = 1.0, 3.05   # cheese falls
    def kora(t):
        sp, mm = kora_mouth(c, t)
        P = dict(x=PERCH[0], y=PERCH[1], s=KS, f=1, cheese=False, eye=blink_at(t, kb), mouth=sp, look=(0.6, 0.7))
        if t < 1.6:
            P['puff'] = 1.0; P['tilt'] = -0.5; P['eye'] = 0.0; P['mouth'] = max(sp, 0.9); P['wing'] = 0.5+0.3*math.sin(t*20)
            P['hop'] = 6*abs(math.sin(t*14))
        elif t < 3.3:
            P['puff'] = lerp(1.0, 0.0, ramp(t, 1.6, 2.2)); P['tilt'] = lerp(-0.5, 0.3, ramp(t, 1.6, 2.0)); P['wide'] = 1.3; P['look'] = (0.5, 1.0)
            P['mouth'] = 0.35
        else:
            P['look'] = (0.7, 0.8); P['tilt'] = 0.2
            if t < 5.2: P['wide'] = 1.3; P['mouth'] = max(sp, 0.25)
            if 5.4 <= t < 7.0: P['brow'] = -0.8; P['wing'] = 0.6+0.3*math.sin(t*18); P['hop'] = 8*abs(math.sin(t*10))
            if t >= 7.0: P['brow'] = -0.4
            if t >= 11.0: P['look'] = (1.0, 0.4); P['tilt'] = 0.1
        return P
    def fxp(t): return FX if t < 11.0 else FX+260*(t-11.0)
    def fox(t):
        x = fxp(t)
        P = dict(x=x, y=GY, s=FS, f=-1, reed=False, eye=blink_at(t, fb), mouth=c.mouth('ALEPOU', t), smile=1.0, look=(0.6, -0.9), hd=-0.3)
        if t < TD1: P['arms'] = [(math.pi-0.5, 0.1), (math.pi-0.7, 0.2)]; P['wide'] = 1.1   # paws up, ready
        else:
            P['hold'] = lambda cr, x, y: cheese(cr, x+4, y-12, 1.35, 0.1)
            P['arms'] = [(1.5, -1.2), (0.3, -0.5)] if t < 7.0 else [(0.9, -1.4), (0.3, -0.5)]
            if t < 4.0: P['happy'] = True
        if 7.1 <= t < 9.0: P['hd'] = -0.1; P['lean'] = 0.15*pulse(t, 7.1, 8.4, 0.4); P['brow'] = 0.6
        if 9.0 <= t < 11.0: P['hd'] = -0.3; P['brow'] = 0.3
        if 10.6 <= t < 11.0: P['happy'] = True
        if t >= 11.0:
            P['f'] = 1; P['legs'] = fox_walk_legs(x/140); P['lean'] = 0.1; P['hd'] = 0; P['look'] = (0.6, 0); P['tail'] = 0.2*math.sin(t*8)
            P.pop('hold', None); P['bite'] = lambda cr, x, y: cheese(cr, x+6, y, 1.15, 0.05)
        return P
    def cheese_fall(cr, t):
        if TD0 <= t < TD1:
            k = (t-TD0)/(TD1-TD0); K = dict(x=PERCH[0], y=PERCH[1], s=KS, f=1)
            x0, y0 = beak_tip(K); x0 += 6; y0 += 36
            x1, y1 = FX-FS*20, GY-FS*270
            x = lerp(x0, x1, k)+40*math.sin(math.pi*k); y = lerp(y0, y1, k*k)
            cheese(cr, x, y, 1.35*lerp(1, FS*1.0, k), 0.6+k*7.5)
            for j in range(3):  # little motion streaks
                cr.move_to(x-14+j*14, y-30-12*j); cr.line_to(x-14+j*14, y-70-12*j); stroke(cr, (1, 1, 1, 0.5*(1-j/3)), 3)
    def d(t):
        def _d(cr, L):
            K = kora(t); crow(cr, K, t)
            if t < TD0:  # cheese balanced on the open beak, just about to slip
                tx, ty = beak_tip(K); cheese(cr, tx+6, ty+36, 1.35, 0.6+0.1*math.sin(t*20))
            if t < 1.6:
                tx, ty = beak_tip(K); caw_lines(cr, tx+20, ty-30, t, 1.0)
            cheese_fall(cr, t)
            fox5(cr, fox(t), t)
            if 3.05 <= t < 3.6: sparkle(cr, FX-30, GY-FS*240, t, pulse(t, 3.05, 3.6, 0.1), 11)
        return _d
    S.shot(0, 1.6, lambda lt, t: frame('grove', 'morning', (PERCH[0]+80, PERCH[1]-90, 2.2), draw=d(t), shake=(6*math.sin(t*50), 4*math.cos(t*43))))
    S.shot(1.6, 3.4, lambda lt, t: frame('grove', 'morning', campath(t, 1.6, 3.2, (1690, 720, 1.25), (1720, 760, 1.3)), draw=d(t)))
    S.shot(3.4, 5.3, lambda lt, t: frame('grove', 'morning', (FX-20, 790, 1.8), draw=d(t)))
    S.shot(5.3, 7.0, lambda lt, t: frame('grove', 'morning', (PERCH[0]+40, PERCH[1]-60, 2.0), draw=d(t)))
    S.shot(7.0, 11.0, lambda lt, t: frame('grove', 'morning', campath(t, 7.0, 11.0, (1700, 740, 1.35), (1720, 760, 1.4)), draw=d(t)))
    S.shot(11.0, 14.4, lambda lt, t: frame('grove', 'morning', campath(t, 11.0, 14.4, (1900, 700, 1.05), (2100, 700, 1.0)), draw=d(t), fade=ramp(t, 13.8, 14.4)))
    return S

# ======================= SCENE 6 — Kora thinks it over =======================
def s6():
    S = Scene('s6', 20.4); c = S.cues
    c.say('s6_00', 0.6); c.say('s6_01', 4.6); c.say('s6_02', 8.8); c.say('s6_03', 13.0)
    S.music += [(0.0, 8.6, 'lullaby'), (8.6, 20.4, 'theme_soft')]
    S.fx(0.0, 'birds_on', 0.3); S.fx(19.6, 'chime', 0.3)
    kb = auto_blinks(601, 40, 3.0)
    def kora(t):
        sp, mm = kora_mouth(c, t)
        P = dict(x=PERCH[0], y=PERCH[1], s=KS, f=1, cheese=False, eye=blink_at(t, kb), mouth=sp, look=(0.3, 0.7), tilt=0.25, brow=-0.3)
        if t < 4.4: P['eye'] = min(P['eye'], 0.6); P['puff'] = -0.0
        if 4.6 <= t < 8.4: P['look'] = (0.6, 0.6); P['brow'] = -0.5
        if 8.8 <= t:
            P['tilt'] = lerp(0.25, -0.1, ramp(t, 8.8, 9.6)); P['look'] = (0.2, -0.4); P['brow'] = 0.3
            if 11.0 <= t < 12.6: P['happy'] = True
        if t >= 13.0:   # thinking pose: wing tip to her head
            P['wing'] = 0.95*ramp(t, 15.6, 16.2); P['look'] = (-0.3, -0.8); P['tilt'] = -0.15; P['brow'] = 0.5
            if t >= 18.0: P['happy'] = True
        return P
    def d(t):
        def _d(cr, L):
            crow(cr, kora(t), t)
            if t >= 17.6: sparkle(cr, PERCH[0]+20, PERCH[1]-170, t, pulse(t, 17.6, 20.0, 0.3), 5)
        return _d
    S.shot(0, 8.6, lambda lt, t: frame('grove', 'morning', campath(t, 0, 8.6, (1450, 600, 1.4), (PERCH[0]+30, PERCH[1]-60, 2.1)), draw=d(t), fade=1-ramp(t, 0, 0.6)))
    S.shot(8.6, 13.0, lambda lt, t: frame('grove', 'morning', (PERCH[0]+30, PERCH[1]-60, 2.1), draw=d(t)))
    S.shot(13.0, 20.4, lambda lt, t: frame('grove', 'late', campath(t, 13.0, 20.4, (1500, 640, 1.2), (PERCH[0]+20, PERCH[1]-50, 1.7)), draw=d(t),
                                            fade=max(1-ramp(t, 13.0, 13.6), ramp(t, 19.8, 20.4))))
    return S

# ======================= SCENE 7 — goodnight =======================
def s7():
    S = Scene('s7', 17.9); c = S.cues
    c.say('s7_01', 0.8); c.say('s7_02', 9.6)
    S.music += [(0.0, 11.8, 'lullaby'), (12.8, 17.9, 'theme')]
    S.fx(0.0, 'crickets_on', 0.5); S.fx(12.4, 'puff')
    gb = auto_blinks(701, 30, 3.5)
    def sh2(lt, t):
        cam = campath(t, 0.0, 8.8, (1110, 690, 1.25), (1100, 620, 1.6))
        blow = pulse(t, 12.3, 13.1, 0.15); out = t >= 13.0
        gest = pulse(t, 2.0, 8.0, 0.4)
        def d(cr, L):
            if not out: glow(cr, LAMP[0]+60, LAMP[1]-60, 700, (1, 0.7, 0.3), 0.35)
            P = dict(x=1100, y=905, s=2.4, eye=blink_at(t, gb), mouth=max(c.mouth('GLAFKA', t), 0.6*blow), tilt=0.05*osc(t, 0.35)+0.25*blow,
                     wings=(0.0, 0.9*gest), look=(0.6*blow, 0.3*blow))
            if 11.2 <= t < 11.8: P['wink'] = 1-math.sin(math.pi*(t-11.2)/0.6)
            owl(cr, P, t)
            if not out: lamp(cr, LAMP[0], LAMP[1], 1.7, 1-0.6*ramp(t, 12.5, 13.0), t)
            else:
                lamp(cr, LAMP[0], LAMP[1], 1.7, 0, t)
                k = clamp((t-13.0)/1.2)
                for j in range(6):
                    ell(cr, LAMP[0]+62+math.sin(j+t*2)*10*k, LAMP[1]-60-j*18-k*60, 6+j*2, 4+j, 0); fill(cr, (0.8, 0.8, 0.85, 0.35*(1-k)))
        return frame('hollow', 'night', cam, draw=d, extra_grade=(0, 0, 0.05, 0.55*ramp(t, 13.0, 13.3)), fade=max(1-ramp(t, 0, 0.6), ramp(t, 13.1, 13.6)))
    S.shot(0, 13.6, sh2)
    def sh3(lt, t):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(s)
        title_card5(cr, ramp(lt, 0.2, 1.2)*(1-ramp(lt, 3.4, 4.2)))
        return s
    S.shot(13.6, 17.9, sh3)
    return S
