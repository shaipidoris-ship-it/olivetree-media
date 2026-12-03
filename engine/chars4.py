"""Episode 04 cast: Myrto the ant (+ ant helpers), Tzitzi the grasshopper, and props.
Same style as chars.py: flat fill + 4px umber outline, eye()/mouth() helpers, lip-sync via P['mouth']."""
from chars import *

ANT = dict(body=hexc('#9A4A30'), dark=hexc('#6E3020'), belly=hexc('#C9805A'), band=hexc('#E8B53C'), flower=hexc('#F4F1E6'),
           eye=hexc('#3E2C1E'), apron=hexc('#6E8B3D'))
HELPER_COLS = [hexc('#8A4530'), hexc('#A0583A'), hexc('#7E3C2A'), hexc('#94503A')]
GH = dict(body=hexc('#7FAE5B'), dark=hexc('#55803A'), belly=hexc('#D9E2A2'), eye=hexc('#4E6B33'), scarf=hexc('#B8432F'),
          hat=hexc('#D9B86A'), hatband=hexc('#3E7CB1'), wood=hexc('#B5793F'), wood2=hexc('#8A5A2E'))


def _leg(cr, a, b, c, w, col, foot=True):
    capsule(cr, a, b, w, col, 3); capsule(cr, b, c, w*0.85, col, 3)
    if foot: ell(cr, c[0]+5, c[1]-2, w*0.9, w*0.45); fill_stroke(cr, col, 3)


def _antenna(cr, x, y, t, ph, k=1.0, col=OUT, tip=None, wob=1.0):
    sw = 6*math.sin(t*2.3+ph)*wob
    ex, ey = x+24*k+sw, y-46
    cr.move_to(x, y); cr.curve_to(x+4*k, y-22, x+16*k+sw*0.5, y-36, ex, ey); stroke(cr, col+(1,), 3.5)
    ell(cr, ex, ey, 6, 6); fill_stroke(cr, tip or ANT['body'], 2.5)


def ant(cr, P, t=0):
    """Origin = between the feet on the ground; faces +x for f=1. ~200px tall at s=1.
    P: walk (phase), wamp, carry (callable(cr, x, y) drawn above head), arms, eye, look, mouth, smile, happy, brow,
       band (headband with flower), col (body colour), shiver, hop, lean, wave."""
    c = dict(ANT);
    if 'col' in P: c['body'] = P['col']; c['dark'] = shade(P['col'], 0.72)
    sh = P.get('shiver', 0)*math.sin(t*40)*2.5
    cr.save(); cr.translate(P['x']+sh, P['y']-P.get('hop', 0)); s = P.get('s', 1); cr.scale(s*P.get('f', 1), s)
    walk = P.get('walk', None); wamp = P.get('wamp', 1.0); lean = P.get('lean', 0.0)
    bob = abs(math.sin(2*math.pi*walk))*5*wamp if walk is not None else 0
    cr.translate(0, -bob)
    # hind legs (the two it stands on)
    def hind(i, col):
        if walk is not None:
            a = 2*math.pi*walk+i*math.pi; fx = 6+math.sin(a)*22*wamp; lift = max(0, math.cos(a))*12*wamp
        else:
            fx = -6+i*16; lift = 0
        hip = (-4+i*6, -66); knee = (hip[0]+(fx-hip[0])*0.4-10, -36-lift*0.5)
        _leg(cr, hip, knee, (fx, -6-lift+bob), 11, col)
    hind(1, c['dark'])
    # abdomen (behind, round, striped)
    cr.save(); cr.translate(-34, -74); cr.rotate(-0.35+0.04*math.sin(t*1.7))
    ell(cr, 0, 0, 38, 30); fill_stroke(cr, c['body'])
    cr.save(); ell(cr, 0, 0, 38, 30); cr.clip()
    for k in (-14, 0, 14):
        cr.move_to(k-6, -32); cr.curve_to(k+2, -10, k+2, 10, k-6, 32); stroke(cr, c['dark']+(0,) if False else (c['dark'][0], c['dark'][1], c['dark'][2], 0.6), 4)
    ell(cr, 10, -12, 12, 6, -0.4); fill(cr, (1, 1, 1, 0.18))
    cr.restore(); cr.restore()
    # far arm + far middle leg
    arms = P.get('arms', None)
    if P.get('carry'): arms = [(math.pi-0.55, -0.35), (math.pi-0.75, -0.25)]
    if arms is None: arms = [(0.35+0.1*math.sin(t*1.3), -0.6), (0.15, -0.45)]
    if P.get('wave'):
        arms = [(math.pi-0.5+0.35*math.sin(t*9), 0.3), arms[1]]
    sho = (6+lean*30, -112)
    def arm(i, col):
        a, b = arms[i]; e = add(sho, vecd(a, 28)); h = add(e, vecd(a+b, 26))
        capsule(cr, sho, e, 10, col, 3); capsule(cr, e, h, 9, col, 3); ell(cr, h[0], h[1], 7, 7); fill_stroke(cr, col, 3); return h
    def mid(i, col):
        ph = 2*math.pi*(walk or 0)+i*math.pi
        a = (4, -92); b = (16+i*6, -78+4*math.sin(ph)); cc = (24+i*8+6*math.sin(ph)*wamp*(walk is not None), -62)
        capsule(cr, a, b, 8, col, 3); capsule(cr, b, cc, 7, col, 3)
    if P.get('carry'):
        for i, col, dx in ((1, c['dark'], 10), (0, c['body'], 0)):
            pass
    arm(1, c['dark']) if not P.get('carry') else None
    mid(1, c['dark'])
    # thorax (upright) + waist
    cr.save(); cr.translate(0, -92); cr.rotate(lean)
    ell(cr, -6, 22, 10, 10); fill_stroke(cr, c['body'])
    ell(cr, 0, 0, 20, 30); fill_stroke(cr, c['body'])
    ell(cr, 6, 4, 10, 18); fill(cr, c['belly'])
    if P.get('apron', True):
        cr.move_to(-14, 6); cr.curve_to(-12, 30, 14, 34, 18, 10); cr.line_to(14, -6); cr.curve_to(4, 0, -8, 0, -14, 6); cr.close_path()
        fill_stroke(cr, c['apron'], 3)
    cr.restore()
    hind(0, c['body']); mid(0, c['body'])
    if P.get('carry'):   # both arms up behind the head, hands steadying the load
        for col, dx in ((c['dark'], 14), (c['body'], 0)):
            e = (-30+dx+lean*40, -150); hnd = (-20+dx+lean*60, -194+2*math.sin(t*6))
            capsule(cr, (6+dx*0.3+lean*30, -112), e, 10, col, 3); capsule(cr, e, hnd, 9, col, 3); ell(cr, hnd[0], hnd[1], 7, 7); fill_stroke(cr, col, 3)
    # head
    hx, hy = 10+lean*60, -152
    cr.save(); cr.translate(hx, hy); cr.rotate(P.get('hd', 0))
    _antenna(cr, -6, -26, t, 0.0, 0.7, tip=c['body'])
    _antenna(cr, 8, -28, t, 1.3, 1.0, tip=c['body'])
    ell(cr, 0, 0, 34, 31); fill_stroke(cr, c['body'])
    ell(cr, -10, -12, 14, 8, -0.5); fill(cr, (1, 1, 1, 0.15))
    if P.get('band', True):
        cr.save(); ell(cr, 0, 0, 34, 31); cr.clip()
        cr.move_to(-40, -10); cr.curve_to(-20, -26, 20, -28, 40, -14); stroke(cr, c['band'], 9); cr.restore()
        cr.move_to(-36, -11); cr.curve_to(-20, -27, 20, -29, 38, -15); stroke(cr, OUT+(0.6,), 1.5)
        for k in range(5):
            a = k*2*math.pi/5+t*0.3; ell(cr, -20+math.cos(a)*7, -22+math.sin(a)*7, 6, 4, a); fill_stroke(cr, c['flower'], 2)
        ell(cr, -20, -22, 3.5, 3.5); fill(cr, c['band'])
    P2 = dict(P); P2['lidcol'] = c['body']
    eye(cr, 12, -2, 11, 13, c['eye'], P2, ir=8.5)
    if 'brow' in P: brow(cr, 13, -20, 20, P['brow'])
    mo = P.get('mouth', 0)
    mouth(cr, 22, 16, 18, mo, P.get('smile', 0.6))
    if P.get('blush', 0.5): ell(cr, 26, 8, 6, 3.5); fill(cr, (0.95, 0.5, 0.45, 0.45*P.get('blush', 0.5)))
    cr.restore()
    if P.get('carry'):
        P['carry'](cr, hx+6, hy-58+2*math.sin(t*6))
    h = arm(0, c['body']) if not P.get('carry') else (0, 0)
    if P.get('hold'): P['hold'](cr, h)
    cr.restore()


def helper_ant(cr, P, t=0):
    """Small worker ants: no headband, no apron, varied colours."""
    Q = dict(band=False, apron=False, blush=0.3, smile=0.8)
    Q.update(P); ant(cr, Q, t)


def grain(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(0, -34); cr.curve_to(24, -30, 26, 20, 0, 28); cr.curve_to(-26, 20, -24, -30, 0, -34); cr.close_path()
    fill_stroke(cr, hexc('#E2B65A'), 3)
    cr.move_to(0, -28); cr.curve_to(4, -6, 4, 6, 0, 22); stroke(cr, hexc('#B98A35', 1), 2.5)
    ell(cr, -8, -10, 4, 8, 0.2); fill(cr, (1, 1, 1, 0.35))
    cr.restore()


def seed(cr, x, y, s=1.0, col=hexc('#8A5A2E')):
    ell(cr, x, y, 14*s, 10*s, 0.3); fill_stroke(cr, col, 2.5*s); ell(cr, x-4*s, y-3*s, 4*s, 2.5*s, 0.3); fill(cr, (1, 1, 1, 0.3))


def olive_big(cr, x, y, s=1.0):
    ell(cr, x, y, 22*s, 28*s, 0.4); fill_stroke(cr, hexc('#3F3A5A'), 3); ell(cr, x-7*s, y-9*s, 6*s, 9*s, 0.4); fill(cr, (1, 1, 1, 0.3))


def crumb(cr, x, y, s=1.0):
    cr.move_to(x-20*s, y+10*s); cr.line_to(x-14*s, y-14*s); cr.line_to(x+8*s, y-18*s); cr.line_to(x+22*s, y-2*s); cr.line_to(x+14*s, y+14*s); cr.close_path()
    fill_stroke(cr, hexc('#D9A55A'), 3); ell(cr, x, y, 8*s, 5*s); fill(cr, hexc('#F1D9A0'))


def bouzouki(cr, x, y, rot, s=1.0, strum=0.0):
    """Little bouzouki: bowl centred at (x, y), neck along +x after rotation."""
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    rrect(cr, 30, -6, 92, 12, 4); fill_stroke(cr, GH['wood2'], 3)
    for k in range(5): cr.move_to(44+k*16, -6); cr.line_to(44+k*16, 6)
    stroke(cr, (0.9, 0.85, 0.7, 0.8), 1.5)
    rrect(cr, 118, -10, 26, 20, 6); fill_stroke(cr, GH['wood2'], 3)
    for k in (-1, 1): ell(cr, 128+k*0, -14*k, 4, 4); fill_stroke(cr, GH['hat'], 2)
    cr.move_to(-46, 0); cr.curve_to(-46, -40, 20, -32, 36, 0); cr.curve_to(20, 32, -46, 40, -46, 0); cr.close_path()
    fill_stroke(cr, GH['wood'], 3.5)
    cr.save(); cr.move_to(-46, 0); cr.curve_to(-46, -40, 20, -32, 36, 0); cr.curve_to(20, 32, -46, 40, -46, 0); cr.clip()
    for k in range(-30, 40, 12): cr.move_to(-50, k); cr.curve_to(-10, k-8, 10, k-8, 40, k)
    stroke(cr, (GH['wood2'][0], GH['wood2'][1], GH['wood2'][2], 0.5), 2); cr.restore()
    ell(cr, 0, 0, 10, 10); fill_stroke(cr, hexc('#3B2A20'), 2)
    vib = strum*2
    for k in (-3, 0, 3):
        cr.move_to(-30, k); cr.curve_to(20, k+vib*math.sin(k+1), 80, k-vib, 130, k*0.6)
    stroke(cr, (0.95, 0.92, 0.8, 0.9), 1.2)
    cr.restore()


def grasshopper(cr, P, t=0):
    """Tzitzi. Origin = ground under the hind feet; faces +x for f=1. ~300px tall at s=1 (to antenna tips more).
    P: sit (0..1, sits on a stone/ledge: hips lowered), play (strum amount), hop, walk, eye, look, mouth, smile, happy,
       brow, shiver, hat (bool), lean, arms (override), hug (0..1 arms around self), bz (bool, holds bouzouki)."""
    c = GH
    sh = P.get('shiver', 0)*math.sin(t*40)*3
    cr.save(); cr.translate(P['x']+sh, P['y']-P.get('hop', 0)); s = P.get('s', 1); cr.scale(s*P.get('f', 1), s)
    sit = P.get('sit', 0.0); walk = P.get('walk', None); wamp = P.get('wamp', 1.0)
    lean = P.get('lean', 0.0); play = P.get('play', 0.0); hug = P.get('hug', 0.0)
    bob = abs(math.sin(2*math.pi*walk))*6*wamp if walk is not None else 0
    tap = max(0, math.sin(t*2*math.pi*2.2))*6*play  # foot tapping while playing
    hipy = -100+40*sit-bob
    hip = (-10, hipy)
    # far hind leg (the big zig-zag one)
    def hindleg(i, col):
        ph = 2*math.pi*(walk or 0)+i*math.pi
        fx = -30+i*24+(math.sin(ph)*24*wamp if walk is not None else 0)
        lift = max(0, math.cos(ph))*14*wamp if walk is not None else (tap if i == 0 else 0)
        knee = (hip[0]-48+i*10, hipy-70+sit*20)
        # thigh: fat tapered
        cr.save()
        dx, dy = knee[0]-hip[0], knee[1]-hip[1]; L = math.hypot(dx, dy); ang = math.atan2(dy, dx)
        cr.translate(*hip); cr.rotate(ang)
        cr.move_to(0, -16); cr.curve_to(L*0.4, -22, L*0.8, -10, L+6, -4); cr.curve_to(L+10, 4, L*0.8, 10, L*0.3, 16); cr.curve_to(0, 18, -8, 6, 0, -16)
        cr.close_path(); fill_stroke(cr, col, 3.5)
        for k in range(3):
            cr.move_to(L*0.25+k*L*0.2, -12); cr.line_to(L*0.32+k*L*0.2, 8)
        stroke(cr, (c['dark'][0], c['dark'][1], c['dark'][2], 0.6), 2.5)
        cr.restore()
        capsule(cr, knee, (fx, -8-lift), 9, col, 3)
        ell(cr, fx+8, -6-lift, 12, 5); fill_stroke(cr, col, 3)
    hindleg(1, c['dark'])
    # abdomen: long, sloping back
    cr.save(); cr.translate(hip[0]-44, hipy+4); cr.rotate(0.28+0.03*math.sin(t*1.5))
    cr.move_to(54, -20); cr.curve_to(10, -26, -50, -20, -70, -2); cr.curve_to(-50, 16, 10, 22, 54, 18); cr.close_path()
    fill_stroke(cr, c['body'])
    cr.save(); cr.move_to(54, -20); cr.curve_to(10, -26, -50, -20, -70, -2); cr.curve_to(-50, 16, 10, 22, 54, 18); cr.clip()
    cr.move_to(54, 6); cr.curve_to(10, 10, -50, 10, -70, 4); cr.line_to(-70, 30); cr.line_to(54, 30); cr.close_path(); fill(cr, c['belly'])
    for k in range(5): cr.move_to(36-k*20, -24); cr.curve_to(32-k*20, -4, 32-k*20, 10, 36-k*20, 24)
    stroke(cr, (c['dark'][0], c['dark'][1], c['dark'][2], 0.55), 2.5)
    cr.restore(); cr.restore()
    # wings folded along the back
    cr.save(); cr.translate(hip[0]-10, hipy-30); cr.rotate(0.35)
    cr.move_to(10, -6); cr.curve_to(-30, -14, -80, -8, -96, 4); cr.curve_to(-70, 10, -20, 10, 10, 6); cr.close_path()
    fill_stroke(cr, mix(c['body'], c['belly'], 0.35), 3)
    cr.move_to(4, 0); cr.curve_to(-30, -2, -60, 0, -88, 4); stroke(cr, (c['dark'][0], c['dark'][1], c['dark'][2], 0.5), 2)
    cr.restore()
    # middle legs
    for i, col in ((1, c['dark']), (0, c['body'])):
        a = (hip[0]+14, hipy-30); b = (hip[0]+30+i*8, hipy-14); cc = (hip[0]+24+i*12, hipy+14)
        capsule(cr, a, b, 8, col, 3); capsule(cr, b, cc, 7, col, 3)
    # thorax
    tx, ty = hip[0]+16+lean*40, hipy-58
    cr.save(); cr.translate(tx, ty); cr.rotate(lean*0.8)
    ell(cr, 0, 0, 26, 40); fill_stroke(cr, c['body'])
    ell(cr, 8, 8, 12, 26); fill(cr, c['belly'])
    cr.restore()
    hindleg(0, c['body'])
    # head
    hx, hy = tx+14+lean*50, ty-70
    hd = P.get('hd', 0)+0.05*math.sin(t*2*math.pi*1.1)*play
    # arms
    sho = (tx+6, ty-22)
    bz = P.get('bz', True) and hug < 0.5 and not P.get('carry')
    if P.get('carry'):
        arms = [(math.pi+0.55, 0.9), (math.pi+0.35, 1.0)]
    elif P.get('arms'):
        arms = P['arms']
    elif bz:
        st = math.sin(t*2*math.pi*4.4)*play
        arms = [(0.55+0.18*st, -1.35), (2.0, -0.9)]   # strum hand at bowl / fret hand up the neck
    else:
        arms = [(0.4+1.2*hug, -0.8-1.2*hug), (0.25+1.1*hug, -0.6-1.3*hug)]
    def arm(i, col):
        a, b = arms[i]; e = add(sho, vecd(a, 36)); h = add(e, vecd(a+b, 34))
        capsule(cr, sho, e, 10, col, 3); capsule(cr, e, h, 9, col, 3); ell(cr, h[0], h[1], 7, 7); fill_stroke(cr, col, 3); return h
    arm(1, c['dark'])
    # neckerchief
    cr.move_to(tx-20, ty-30); cr.curve_to(tx-4, ty-18, tx+16, ty-20, tx+26, ty-34); cr.line_to(tx+12, ty-4); cr.line_to(tx+4, ty-24); cr.close_path()
    fill_stroke(cr, c['scarf'], 3)
    cr.save(); cr.translate(hx, hy); cr.rotate(hd)
    # antennae (long, sweeping back)
    for k, ph in ((0, 0.0), (1, 1.1)):
        sw = 8*math.sin(t*1.8+ph)
        cr.move_to(4+k*8, -24); cr.curve_to(-6+k*6, -90, -60+sw, -130, -120+sw-k*14, -120+k*14); stroke(cr, OUT+(1,), 3.5)
    cr.move_to(-30, 22); cr.curve_to(-36, -30, 10, -42, 34, -20); cr.curve_to(48, -4, 50, 22, 34, 34); cr.curve_to(14, 46, -20, 44, -30, 22); cr.close_path()
    fill_stroke(cr, c['body'])
    ell(cr, -12, -18, 12, 6, -0.4); fill(cr, (1, 1, 1, 0.18))
    P2 = dict(P); P2['lidcol'] = c['body']
    eye(cr, 14, -6, 14, 17, c['eye'], P2, ir=10)
    if 'brow' in P: brow(cr, 14, -28, 24, P['brow'])
    mouth(cr, 34, 22, 16, P.get('mouth', 0), P.get('smile', 0.7))
    if P.get('chatter'):
        for k in range(3): cr.move_to(28+k*5, 24); cr.line_to(28+k*5, 30 + 3*math.sin(t*50+k))
        stroke(cr, OUT+(1,), 2)
    if P.get('hat', True):
        cr.save(); cr.translate(-4, -30); cr.rotate(-0.18)
        ell(cr, 0, 6, 46, 9); fill_stroke(cr, c['hat'], 3)
        cr.move_to(-26, 6); cr.curve_to(-26, -26, 26, -26, 26, 6); cr.close_path(); fill_stroke(cr, c['hat'], 3)
        cr.move_to(-25, -2); cr.line_to(25, -2); stroke(cr, c['hatband'], 6)
        cr.restore()
    cr.restore()
    if bz:
        bouzouki(cr, tx+6, ty+18, -0.5, 0.85, strum=play*abs(math.sin(t*2*math.pi*4.4)))
    if P.get('carry'): P['carry'](cr, hx-2, hy-86+2*math.sin(t*6))
    arm(0, c['body'])
    if P.get('hold'): P['hold'](cr, add(sho, (0, 0)))
    cr.restore()


def note_float(cr, x, y, t, t0, seed=0, n=4, col=(0.98, 0.92, 0.6)):
    """Musical notes drifting up from (x, y)."""
    r = random.Random(seed)
    for i in range(n):
        ph = ((t-t0)*0.45+i/n) % 1
        xx = x+ph*90+math.sin(ph*7+i)*14+r.uniform(-10, 10); yy = y-ph*160
        a = math.sin(math.pi*ph)
        ell(cr, xx, yy, 9, 7, -0.4); fill(cr, (col[0], col[1], col[2], a)); stroke_col = OUT+(a,)
        cr.move_to(xx+8, yy-2); cr.line_to(xx+8, yy-30); stroke(cr, stroke_col, 3)
        if i % 2: cr.move_to(xx+8, yy-30); cr.line_to(xx+20, yy-24); stroke(cr, stroke_col, 3)
        ell(cr, xx, yy, 9, 7, -0.4); stroke(cr, stroke_col, 2.2)


def snowflakes(cr, t, box, n=70, seed=9, k=1.0, wind=20):
    r = random.Random(seed); x0, y0, x1, y1 = box
    for i in range(int(n*k)):
        sp = r.uniform(40, 90); x = r.uniform(x0, x1); ph = r.uniform(0, 1)
        y = y0+((t*sp+ph*(y1-y0)) % (y1-y0)); xx = x+math.sin(t*0.8+i)*18+wind*t*0.3 % 40
        rr = r.uniform(3, 7)
        ell(cr, xx, y, rr, rr); fill(cr, (1, 1, 1, 0.85))


def leaf_fall(cr, t, box, n=24, seed=3, k=1.0):
    r = random.Random(seed); x0, y0, x1, y1 = box
    cols = [hexc('#D98A3A'), hexc('#C9643B'), hexc('#E8B53C'), hexc('#A8743A')]
    for i in range(int(n*k)):
        sp = r.uniform(50, 100); ph = r.uniform(0, 1)
        y = y0+((t*sp+ph*(y1-y0)) % (y1-y0)); x = r.uniform(x0, x1)+math.sin(t*1.2+i)*40
        cr.save(); cr.translate(x, y); cr.rotate(math.sin(t*2+i)*1.2)
        cr.move_to(0, -12); cr.curve_to(10, -6, 10, 6, 0, 12); cr.curve_to(-10, 6, -10, -6, 0, -12); cr.close_path()
        fill_stroke(cr, r.choice(cols), 2); cr.restore()
