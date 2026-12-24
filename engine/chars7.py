"""Episode 07 cast: Elia (country mouse), Fotis (town mouse), Zuzu (the house cat), props (seeds, peas, blackberry,
hay, suitcase, bundle, honey cake, cheese, grapes, figs, candle)."""
from chars import *

K = 2.3                     # mouse drawing units -> world px at s=1 (a mouse stands ~300 px)
Q = 1.0/K                   # keeps outlines at ~4 px whatever the scale
ELIA = dict(fur=hexc('#B08A62'), belly=hexc('#F1E3CC'), pink=hexc('#E9A79C'), tail=hexc('#D9A496'), kerchief=hexc('#6E9B4A'), iris=hexc('#3A2616'))
FOTIS = dict(fur=hexc('#A2A6AE'), belly=hexc('#EEF0F2'), pink=hexc('#E7A9A6'), tail=hexc('#D8A9A6'), coat=hexc('#3E6FA8'),
             tie=hexc('#C8382E'), hat=hexc('#E8C877'), band=hexc('#C8382E'), iris=hexc('#2A2230'))

def mouse7(cr, P, t=0):
    """Origin = feet. f=1 faces right. who: 'elia' | 'fotis'. arms [(a, b)]*2 (vecd angles: 0 = down, + = forward),
    run (phase) for scurrying feet, lean, hd (head tilt), hop, rot, eye/look/happy/wide, brow (+ raised / - worried),
    mouth, smile, chew, blush, hold(fn(cr, hand_xy)) drawn in the front hand, hat (Fotis, default True), shiver."""
    who = P.get('who', 'elia'); c = ELIA if who == 'elia' else FOTIS
    s = P.get('s', 1.0)*K; sh = P.get('shiver', 0.0)
    cr.save(); cr.translate(P['x']+sh*3*math.sin(t*60), P['y']-P.get('hop', 0)); cr.scale(s*P.get('f', 1), s)
    if 'rot' in P: cr.rotate(P['rot'])
    run = P.get('run', None); dk = shade(c['fur'], 0.82); lean = P.get('lean', 0.0)
    lw = 4.2*Q
    # tail
    tw = math.sin(t*4+(1 if who == 'fotis' else 0))*6*(1+P.get('tailwag', 0))
    for w, col in ((8, OUT+(1,)), (4.4, c['tail'])):
        cr.move_to(-16, -22); cr.curve_to(-50, -10+tw, -70, -40-tw, -96, -30+tw); stroke(cr, col, w*0.9)
    def foot(i, col):
        if run is not None:
            a = 2*math.pi*run+i*math.pi; fx = 4+math.sin(a)*15; fy = -max(0, math.cos(a))*9
        else:
            fx = 2+i*10; fy = 0
        capsule(cr, (fx-2, -22), (fx, fy-5), 11, col, lw); ell(cr, fx+7, fy-4, 11, 5.5); fill_stroke(cr, c['pink'], lw*0.8)
    foot(1, dk)
    arms = P.get('arms', [(0.4, -0.6), (0.3, -0.5)])
    sho = (8+lean*30, -56)
    def arm(i, col):
        a, b = arms[i]; e = add(sho, vecd(a, 17)); h = add(e, vecd(a+b, 15))
        capsule(cr, sho, e, 9, col, lw*0.85); capsule(cr, e, h, 8, col, lw*0.85); ell(cr, h[0], h[1], 5, 5); fill_stroke(cr, c['pink'], lw*0.7); return h
    arm(1, dk)
    # body
    cr.save(); cr.translate(0, -36); cr.rotate(lean)
    ell(cr, 0, 0, 22, 30); fill_stroke(cr, c['fur'], lw)
    cr.save(); ell(cr, 0, 0, 22, 30); cr.clip(); ell(cr, 9, 6, 13, 22); fill(cr, c['belly'])
    if who == 'fotis':   # little blue waistcoat with gold buttons
        cr.move_to(-30, -34); cr.line_to(6, -34); cr.line_to(10, -10); cr.line_to(16, 18); cr.line_to(-30, 34); cr.close_path(); fill(cr, c['coat'])
        cr.move_to(6, -34); cr.line_to(10, -10); cr.line_to(16, 18); stroke(cr, shade(c['coat'], 0.7), 2.2*Q*2)
        for by in (-4, 8): ell(cr, 13, by, 2.4, 2.4); fill(cr, hexc('#E8B53C'))
    cr.restore(); ell(cr, 0, 0, 22, 30); stroke(cr, OUT+(1,), lw)
    cr.restore()
    foot(0, c['fur'])
    hx, hy = 14+lean*40, -86
    # neckwear
    nx, ny = 8+lean*34, -62
    if who == 'elia':
        cr.move_to(nx-16, ny-4); cr.curve_to(nx-4, ny+4, nx+12, ny+2, nx+20, ny-6); cr.line_to(nx+8, ny+16); cr.close_path(); fill_stroke(cr, c['kerchief'], lw*0.8)
        for dx, dy in ((0, 2), (8, 6)): ell(cr, nx+dx, ny+dy, 1.6, 1.6); fill(cr, (1, 1, 1, 0.9))
    else:
        for sd in (-1, 1):
            cr.move_to(nx+8, ny); cr.line_to(nx+8+sd*11, ny-7); cr.line_to(nx+8+sd*11, ny+7); cr.close_path(); fill_stroke(cr, c['tie'], lw*0.75)
        ell(cr, nx+8, ny, 3.4, 3.4); fill_stroke(cr, shade(c['tie'], 0.8), lw*0.6)
    cr.save(); cr.translate(hx, hy); cr.rotate(P.get('hd', 0))
    for ex, ey, r, col in ((-14, -26, 18, dk), (10, -30, 20, c['fur'])):
        ell(cr, ex, ey, r, r); fill_stroke(cr, col, lw*0.85); ell(cr, ex+1, ey+1, r*0.6, r*0.6); fill(cr, c['pink'])
    ell(cr, 0, 0, 26, 22); fill_stroke(cr, c['fur'], lw*0.85)
    cr.move_to(14, -10); cr.curve_to(30, -10, 40, -6, 44, 0); cr.curve_to(40, 8, 28, 12, 12, 12); cr.close_path(); fill_stroke(cr, c['fur'], lw*0.85)
    sn = 1.5*math.sin(t*18)*P.get('sniff', 0)
    ell(cr, 45+sn, -1, 5.5, 5); fill_stroke(cr, c['pink'], lw*0.7)
    if who == 'elia':       # a daisy behind her ear
        dx, dy = -4, -40
        for k in range(8):
            a = k*math.pi/4; ell(cr, dx+math.cos(a)*6.5, dy+math.sin(a)*6.5, 5, 2.4, a); fill_stroke(cr, (1, 1, 0.97, 1), 1.2*Q*2)
        ell(cr, dx, dy, 3.4, 3.4); fill_stroke(cr, hexc('#E8B53C'), 1.0*Q*2)
    elif P.get('hat', True):  # straw boater
        cr.save(); cr.translate(-2, -28); cr.rotate(-0.12)
        ell(cr, 0, 2, 26, 5.5); fill_stroke(cr, c['hat'], lw*0.75)
        cr.move_to(-15, 1); cr.line_to(-14, -12); cr.curve_to(-6, -15, 6, -15, 14, -12); cr.line_to(15, 1); cr.close_path(); fill_stroke(cr, c['hat'], lw*0.75)
        cr.rectangle(-14.5, -6, 29.5, 5); fill(cr, c['band']); cr.move_to(-15, 1); cr.line_to(-14, -12); cr.curve_to(-6, -15, 6, -15, 14, -12); cr.line_to(15, 1); stroke(cr, OUT+(1,), lw*0.75)
        cr.restore()
    P2 = dict(P); P2['lidcol'] = c['fur']
    eye(cr, 8, -4, 7, 8, c['iris'], P2, ir=6)
    b = P.get('brow', None)
    if b is not None:
        cr.move_to(1, -15-2*b); cr.curve_to(6, -18-4*b, 11, -18-3*b, 16, -14+3*b*(-1 if b < 0 else 0.3)); stroke(cr, OUT+(1,), lw*0.75)
    mo = P.get('mouth', 0); ch = P.get('chew', 0)
    if ch > 0: mo = max(mo, 0.25+0.25*math.sin(t*16))*ch
    if mo > 0.08:
        ell(cr, 30, 12, 6, 2+mo*7); fill_stroke(cr, hexc('#4A1E1E'), lw*0.6)
        cr.rectangle(27.5, 10.5, 2.6, 3.2); cr.rectangle(30.4, 10.5, 2.6, 3.2); fill(cr, (1, 1, 1, 1))
    else:
        sm = P.get('smile', 0.6)
        cr.move_to(24, 10-sm); cr.curve_to(28, 12+sm*3, 32, 12+sm*3, 36, 10-sm); stroke(cr, OUT+(1,), lw*0.65)
    if P.get('blush'):
        ell(cr, 18, 7, 6, 3.5); fill(cr, (0.95, 0.5, 0.45, 0.55*P['blush']))
    for k in (-1, 0, 1):
        cr.move_to(40+sn, 2+k*3); cr.line_to(60+sn, -2+k*7)
    stroke(cr, OUT+(0.55,), 1.3*Q*2)
    cr.restore()
    h = arm(0, c['fur'])
    if P.get('hold'): P['hold'](cr, h)
    cr.restore()

def M_(who, x, y, f, t, c, bl, **kw):
    spk = who.upper()
    P = dict(who=who, x=x, y=y, s=1.0, f=f, eye=blink_at(t, bl), mouth=c.mouth(spk, t), smile=0.7, look=(0.5, 0))
    P.update(kw); return P

def scurry(P, t, speed=1.0):
    P['run'] = t*3.2*speed; P['lean'] = 0.35; P['hop'] = 6*abs(math.sin(t*3.2*speed*math.pi)); P['arms'] = [(1.2, -1.2), (1.0, -1.2)]; return P

# ---------------- props (drawn in mouse units, pass world scale) ----------------
def seed(cr, x, y, s=1.0, rot=0.3):
    ell(cr, x, y, 9*s, 5.5*s, rot); fill_stroke(cr, hexc('#D9B86A'), 2.5)
    cr.move_to(x-6*s*math.cos(rot), y-6*s*math.sin(rot)); cr.line_to(x+6*s*math.cos(rot), y+6*s*math.sin(rot)); stroke(cr, hexc('#A88A44'), 1.6)
def pea(cr, x, y, s=1.0):
    ell(cr, x, y, 7*s, 7*s); fill_stroke(cr, hexc('#B7B25A'), 2.5); ell(cr, x-2*s, y-2.5*s, 2*s, 2*s); fill(cr, (1, 1, 1, 0.45))
def blackberry(cr, x, y, s=1.0):
    for k in range(9):
        a = k*2.4; r = 9*s*math.sqrt(k/9)
        ell(cr, x+math.cos(a)*r, y+math.sin(a)*r, 7*s, 7*s); fill_stroke(cr, hexc('#3B2246'), 2)
        ell(cr, x+math.cos(a)*r-2*s, y+math.sin(a)*r-2*s, 2*s, 2*s); fill(cr, (1, 1, 1, 0.35))
    for k in range(5):
        a = -math.pi/2+(k-2)*0.5; cr.move_to(x, y-14*s); cr.line_to(x+math.cos(a)*10*s, y-14*s+math.sin(a)*6*s-4*s)
    stroke(cr, hexc('#6E8B3D'), 3)
def crumb_hold(kind):
    """hold-callback for mouse hands (local mouse units)."""
    def f(cr, h):
        if kind == 'seed': seed(cr, h[0]+4, h[1]-4, 0.9, -0.6)
        elif kind == 'berry': blackberry(cr, h[0]+6, h[1]-6, 0.45)
        elif kind == 'cheese':
            cr.move_to(h[0]-6, h[1]+4); cr.line_to(h[0]+16, h[1]-8); cr.line_to(h[0]+16, h[1]+6); cr.close_path(); fill_stroke(cr, hexc('#F2C94C'), 1.8)
        elif kind == 'grape': ell(cr, h[0]+5, h[1]-4, 7, 7); fill_stroke(cr, hexc('#7A4A8E'), 1.8); ell(cr, h[0]+3, h[1]-6, 2, 2); fill(cr, (1, 1, 1, 0.5))
        elif kind == 'cake':
            rrect(cr, h[0]-4, h[1]-12, 18, 14, 3); fill_stroke(cr, hexc('#D9A35A'), 1.8); cr.rectangle(h[0]-4, h[1]-12, 18, 4); fill(cr, hexc('#F2C14C'))
        elif kind == 'suitcase':
            cr.move_to(h[0]-5, h[1]); cr.curve_to(h[0]-5, h[1]-9, h[0]+5, h[1]-9, h[0]+5, h[1]); stroke(cr, OUT+(1,), 1.8)
            rrect(cr, h[0]-16, h[1], 32, 22, 3); fill_stroke(cr, hexc('#8A4A2E'), 1.8); cr.rectangle(h[0]-16, h[1]+8, 32, 3); fill(cr, hexc('#E8B53C'))
        elif kind == 'bundle':
            cr.move_to(h[0], h[1]); cr.line_to(h[0]-30, h[1]+10); stroke(cr, hexc('#7A5A3A'), 2.6)
            ell(cr, h[0]-34, h[1]+16, 13, 11); fill_stroke(cr, ELIA['kerchief'], 1.8); ell(cr, h[0]-38, h[1]+13, 1.6, 1.6); fill(cr, (1, 1, 1, 0.9))
    return f

def hay(cr, x, y, w, tod_col=None, seed_=3):
    r = random.Random(seed_)
    ell(cr, x, y-16, w/2, 34); fill_stroke(cr, hexc('#D9B86A'), 4)
    for _ in range(40):
        xx = x+r.uniform(-w/2+20, w/2-20); yy = y-16+r.uniform(-24, 18); a = r.uniform(-0.5, 0.5)
        cr.move_to(xx-26*math.cos(a), yy-26*math.sin(a)); cr.line_to(xx+26*math.cos(a), yy+26*math.sin(a)); stroke(cr, hexc(r.choice(['#C9A050', '#E8CC7A', '#B48A3E'])), 3)

# ---------------- table-top feast (world px) ----------------
def honey_cake(cr, x, y, s=1.0, bite=0.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    ell(cr, 0, 4, 250, 40); fill_stroke(cr, hexc('#F6F1E7'), 4); ell(cr, 0, 0, 216, 30); stroke(cr, hexc('#CFE0EA'), 3)
    cr.move_to(-190, -10); cr.line_to(-190, -170); cr.line_to(190, -170); cr.line_to(190, -10); cr.curve_to(100, 20, -100, 20, -190, -10); cr.close_path(); fill_stroke(cr, hexc('#D9A35A'), 4)
    cr.move_to(-190, -96); cr.curve_to(-100, -70, 100, -70, 190, -96); stroke(cr, hexc('#F2C14C'), 10)
    ell(cr, 0, -170, 190, 34); fill_stroke(cr, hexc('#E8B04A'), 4)
    for k in range(9):   # honey drips
        xx = -170+k*42; L = 30+((k*37) % 40)
        cr.move_to(xx-9, -150); cr.line_to(xx-9, -150+L); cr.arc(xx, -150+L, 9, math.pi, 0); cr.line_to(xx+9, -150); cr.close_path(); fill(cr, hexc('#E8A030'))
    for k in range(7): ell(cr, -120+k*40, -176+(k % 2)*12, 9, 6, 0.4); fill_stroke(cr, hexc('#8A5A2E'), 2)   # walnuts
    ell(cr, -70, -182, 50, 7); fill(cr, (1, 1, 1, 0.35))
    if bite > 0:
        ell(cr, 190, -110, 34*bite, 30*bite); fill(cr, hexc('#C9873E')); ell(cr, 190, -110, 34*bite, 30*bite); stroke(cr, OUT+(1,), 3)
    cr.restore()

def cheese_wheel(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-150, 0); cr.line_to(-150, -110); cr.curve_to(-150, -150, 150, -150, 150, -110); cr.line_to(150, 0); cr.curve_to(150, 30, -150, 30, -150, 0); cr.close_path(); fill_stroke(cr, hexc('#E3A946'), 4)
    ell(cr, 0, -112, 150, 38); fill_stroke(cr, hexc('#F2C94C'), 4)
    cr.move_to(0, -112); cr.line_to(150, -112); cr.line_to(150, 0); cr.line_to(0, 0); cr.close_path(); fill_stroke(cr, hexc('#F7D769'), 4)   # cut wedge face
    for hx, hy, r in ((40, -70, 14), (100, -40, 10), (70, -95, 8), (120, -82, 9), (30, -26, 9)): ell(cr, hx, hy, r, r*0.8); fill(cr, hexc('#D39A2E'))
    cr.restore()

def grapes(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rows = [(-1, 4), (-1, 3), (0, 3), (0, 2), (0, 1)]
    pts = []
    for i, (o, n) in enumerate(rows):
        for j in range(n): pts.append((-(n-1)*22+j*44+o*0, -40-i*38))
    for px, py in reversed(pts):
        ell(cr, px, py, 26, 26); fill_stroke(cr, hexc('#7A4A8E'), 3.5); ell(cr, px-8, py-9, 7, 7); fill(cr, (1, 1, 1, 0.4))
    cr.move_to(0, -220); cr.curve_to(10, -250, 30, -260, 40, -270); stroke(cr, OUT+(1,), 10); cr.move_to(0, -220); cr.curve_to(10, -250, 30, -260, 40, -270); stroke(cr, hexc('#7A5A3A'), 6)
    cr.move_to(20, -250); cr.curve_to(60, -290, 120, -270, 110, -220); cr.curve_to(80, -230, 50, -230, 20, -250); cr.close_path(); fill_stroke(cr, hexc('#6E9B4A'), 3.5)
    cr.restore()

def fig(cr, x, y, s=1.0, cut=False):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(0, -96); cr.curve_to(-20, -70, -64, -60, -64, -28); cr.curve_to(-64, 0, -30, 4, 0, 4); cr.curve_to(30, 4, 64, 0, 64, -28); cr.curve_to(64, -60, 20, -70, 0, -96); cr.close_path()
    fill_stroke(cr, hexc('#6B3B5E'), 4)
    cr.move_to(0, -96); cr.line_to(4, -112); stroke(cr, OUT+(1,), 5)
    if cut:
        ell(cr, 0, -30, 40, 30); fill_stroke(cr, hexc('#E07C70'), 3)
        r = random.Random(2)
        for _ in range(24): ell(cr, r.uniform(-28, 28), -30+r.uniform(-20, 20), 2.2, 2.2); fill(cr, hexc('#F6E2A0'))
    else:
        ell(cr, -24, -40, 10, 18, 0.3); fill(cr, (1, 1, 1, 0.22))
    cr.restore()

def candle(cr, x, y, t, s=1.0, lit=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    if lit > 0:
        glow(cr, 0, -560, 420, (1, 0.72, 0.35), 0.35*lit)
    cr.move_to(-90, 0); cr.curve_to(-90, -30, -30, -40, -26, -70); cr.line_to(-18, -360); cr.line_to(18, -360); cr.line_to(26, -70); cr.curve_to(30, -40, 90, -30, 90, 0); cr.close_path(); fill_stroke(cr, hexc('#C9963B'), 4)
    ell(cr, 0, -360, 60, 14); fill_stroke(cr, hexc('#D9AE5A'), 4)
    rrect(cr, -30, -520, 60, 166, 8); fill_stroke(cr, hexc('#F4EEDC'), 4)
    cr.move_to(-30, -505); cr.curve_to(-22, -470, -34, -460, -28, -440); stroke(cr, hexc('#E6DCC4'), 8)
    cr.move_to(0, -520); cr.line_to(0, -540); stroke(cr, OUT+(1,), 3)
    if lit > 0:
        fl = 1+0.1*osc(t, 7)+0.06*osc(t, 11.3)
        cr.save(); cr.translate(0, -542); cr.scale(lit*fl, lit*fl*(1+0.08*osc(t, 5)))
        cr.move_to(0, 4); cr.curve_to(18, -10, 10, -40, 0, -62); cr.curve_to(-10, -40, -18, -10, 0, 4); fill(cr, (1, 0.62, 0.2, 0.95))
        cr.move_to(0, 0); cr.curve_to(9, -10, 5, -24, 0, -38); cr.curve_to(-5, -24, -9, -10, 0, 0); fill(cr, (1, 0.95, 0.6, 1))
        cr.restore()
    cr.restore()

# ---------------- Zuzu the cat ----------------
CAT = dict(fur=hexc('#E39A4A'), stripe=hexc('#C2702E'), white=hexc('#FBF3E6'), pink=hexc('#EBA3A0'), iris=hexc('#7FAE5B'),
           collar=hexc('#3E7CB1'), bell=hexc('#E8B53C'), nose=hexc('#D9727A'))

def cat_head(cr, P, t):
    """Head at origin, ~300 px wide at scale 1, facing the viewer slightly turned toward +x."""
    c = CAT; yw = P.get('yawn', 0.0); lw = 4.5
    tw = 0.06*math.sin(t*2.2)
    for sd in (-1, 1):   # ears
        ex = sd*96; cr.save(); cr.translate(ex, -92); cr.rotate(sd*(0.25+P.get('ear', 0)*0.3)+tw*sd)
        cr.move_to(-52, 30); cr.curve_to(-40, -40, -10, -80, 4, -92); cr.curve_to(24, -60, 50, -10, 50, 30); cr.close_path(); fill_stroke(cr, c['fur'], lw)
        cr.move_to(-30, 22); cr.curve_to(-22, -20, -6, -50, 2, -62); cr.curve_to(16, -40, 30, -8, 30, 22); cr.close_path(); fill(cr, c['pink'])
        cr.restore()
    def hp():
        cr.move_to(-160, 10); cr.curve_to(-170, -110, -80, -150, 0, -150); cr.curve_to(80, -150, 170, -110, 160, 10)
        cr.curve_to(170, 60, 130, 120, 70, 128); cr.curve_to(30, 140, -30, 140, -70, 128); cr.curve_to(-130, 120, -170, 60, -160, 10); cr.close_path()
    hp(); fill(cr, c['fur'])
    cr.save(); hp(); cr.clip()
    for k, sx in enumerate((-36, 0, 36)):   # forehead stripes
        cr.move_to(sx, -148); cr.curve_to(sx*1.1, -128, sx*0.9, -112, sx*0.8, -98); stroke(cr, c['stripe'], 11)
    for sd in (-1, 1):
        for k in range(2):
            cr.move_to(sd*162, -10+k*34); cr.curve_to(sd*140, -14+k*34, sd*124, -8+k*34, sd*112, -2+k*34); stroke(cr, c['stripe'], 10)
    cr.move_to(-90, 60); cr.curve_to(-100, 10, -40, 4, 0, 24); cr.curve_to(40, 4, 100, 10, 90, 60); cr.curve_to(80, 110, 40, 128, 0, 130); cr.curve_to(-40, 128, -80, 110, -90, 60); cr.close_path()
    fill(cr, c['white'])
    cr.restore()
    hp(); stroke(cr, OUT+(1,), lw)
    # eyes
    lid = P.get('eye', 1.0)
    for sd in (-1, 1):
        ex, ey = sd*62, -24
        if P.get('happy') and lid > 0.5:
            cr.new_path(); cr.arc(ex, ey+14, 26, math.pi*1.15, math.pi*1.85); stroke(cr, OUT+(1,), 6); continue
        P2 = dict(eye=lid, look=P.get('look', (0, 0)), lidcol=c['fur'], wide=P.get('wide', 1.0))
        eye(cr, ex, ey, 30, 34, c['iris'], P2, ir=24)
        if lid > 0.3:   # slit pupil highlight
            px, py = P2['look']; ell(cr, ex+px*10, ey+py*10, 5, 16); fill(cr, (0.08, 0.06, 0.05, 1))
    sn = P.get('sniff', 0.0)*math.sin(t*20)*3
    cr.move_to(-16, 30+sn); cr.line_to(16, 30+sn); cr.line_to(0, 46+sn); cr.close_path(); fill_stroke(cr, c['nose'], 3.5)
    if yw > 0.05:
        h = 14+yw*80
        ell(cr, 0, 66+h*0.45, 30+yw*24, h*0.6); fill_stroke(cr, hexc('#7A2E36'), 4)
        ell(cr, 0, 66+h*0.75, 18+yw*14, h*0.25); fill(cr, hexc('#E07C86'))
        for sd in (-1, 1):
            cr.move_to(sd*18, 60+h*0.1); cr.line_to(sd*12, 72+h*0.1); cr.line_to(sd*6, 60+h*0.1); cr.close_path(); fill(cr, (1, 1, 1, 1))
    else:
        cr.move_to(0, 46+sn); cr.line_to(0, 58); stroke(cr, OUT+(1,), 3.5)
        for sd in (-1, 1):
            cr.move_to(0, 58); cr.curve_to(sd*8, 70, sd*22, 70, sd*30, 58); stroke(cr, OUT+(1,), 3.5)
    for sd in (-1, 1):
        for k in (-1, 0, 1):
            cr.move_to(sd*46, 50+k*10+sn); cr.line_to(sd*150, 36+k*24+sn*1.5)
    stroke(cr, OUT+(0.6,), 2.5)
    for sd in (-1, 1):
        ell(cr, sd*100, 50, 18, 9); fill(cr, (0.95, 0.5, 0.45, 0.25))

def collar(cr, x, y, w, t, jingle=0.0):
    rrect(cr, x-w/2, y-14, w, 28, 12); fill_stroke(cr, CAT['collar'], 4)
    bx = x+8*math.sin(t*18)*jingle; by = y+30
    ell(cr, bx, by, 24, 24); fill_stroke(cr, CAT['bell'], 4); cr.move_to(bx-16, by+4); cr.line_to(bx+16, by+4); stroke(cr, OUT+(1,), 3)
    ell(cr, bx, by+12, 4, 4); fill(cr, OUT+(1,)); ell(cr, bx-8, by-8, 6, 5); fill(cr, (1, 1, 1, 0.6))
    if jingle > 0.2:
        for sd in (-1, 1):
            for k in range(2):
                r = 40+k*18+(t*80 % 18); cr.new_path(); cr.arc(bx, by, r, (0 if sd > 0 else math.pi)-0.5, (0 if sd > 0 else math.pi)+0.5); stroke(cr, (1, 0.95, 0.6, 0.8*jingle*(1-k/2)), 4)

def paw(cr, x, y, s=1.0):
    ell(cr, x, y, 52*s, 34*s); fill_stroke(cr, CAT['white'], 4.5)
    for k in (-1, 0, 1): cr.move_to(x+k*18*s, y+6*s); cr.line_to(x+k*18*s, y+30*s)
    stroke(cr, OUT+(1,), 3)

def cat_peek(cr, x, edge, rise, P, t, s=1.0):
    """Zuzu's head and front paws rising over an edge (table front). rise 0..1."""
    cr.save(); cr.rectangle(-5000, -5000, 10000, edge+5000); cr.clip()
    hy = edge+260*s-rise*430*s
    cr.save(); cr.translate(x, hy); cr.scale(s, s); cr.rotate(P.get('tilt', 0))
    cr.move_to(-150, 80); cr.curve_to(-170, 260, -150, 400, -120, 600); cr.line_to(120, 600); cr.curve_to(150, 400, 170, 260, 150, 80); cr.close_path(); fill_stroke(cr, CAT['fur'], 4.5)
    collar(cr, 0, 124, 250, t, P.get('jingle', 0))
    cat_head(cr, P, t); cr.restore()
    cr.restore()
    pk = clamp((rise-0.55)/0.45)
    if pk > 0:
        for sd in (-1, 1):
            paw(cr, x+sd*110*s, edge-6*s*pk+(1-pk)*60*s, s)

def cat_body(cr, P, t):
    """Zuzu in side view walking / crouching. Origin = feet, f=1 faces right. walk phase, crouch 0..1, head drawn by cat_head."""
    c = CAT; s = P.get('s', 1.0); f = P.get('f', 1); cro = P.get('crouch', 0.0)
    cr.save(); cr.translate(P['x'], P['y']); cr.scale(s*f, s)
    wp = P.get('walk', None)
    by = -330+130*cro
    tl = P.get('tail', 0.0)+0.15*math.sin(t*1.6)
    for w, col in ((52, OUT+(1,)), (43, c['fur'])):
        cr.move_to(-300, by-20); cr.curve_to(-420, by-60, -440, by-260-100*tl, -380, by-360-60*tl); stroke(cr, col, w)
    cr.move_to(-404, by-300-80*tl); cr.line_to(-376, by-340-70*tl); stroke(cr, c['stripe'], 30)
    def leg(px, ph, col):
        if wp is not None:
            a = 2*math.pi*wp+ph; dx = 40*math.sin(a); lift = 30*max(0, math.cos(a))
        else: dx, lift = 0, 0
        knee = (px+dx*0.5, by+120+60*cro*0.0)
        capsule(cr, (px, by+40), (px+dx, -40-lift), 62, col, 4.5)
        ell(cr, px+dx+14, -24-lift, 46, 26); fill_stroke(cr, c['white'], 4.5)
    dk = shade(c['fur'], 0.85)
    leg(-210, math.pi, dk); leg(150, 0, dk)
    ell(cr, -40, by, 290, 150-40*cro); fill_stroke(cr, c['fur'], 4.5)
    cr.save(); ell(cr, -40, by, 290, 150-40*cro); cr.clip()
    for k in range(5): cr.move_to(-220+k*80, by-160); cr.curve_to(-230+k*80, by-90, -210+k*80, by-40, -220+k*80, by-10); stroke(cr, c['stripe'], 16)
    ell(cr, 40, by+120, 240, 60); fill(cr, c['white'])
    cr.restore()
    leg(-150, 0, c['fur']); leg(210, math.pi, c['fur'])
    hx, hy = 290+60*cro, by-150+250*cro
    cr.save(); cr.translate(hx, hy); cr.scale(0.95, 0.95); cr.rotate(P.get('tilt', 0)+0.2*cro)
    collar(cr, -10, 140, 220, t, P.get('jingle', 0))
    cr.scale(f, 1)  # keep the face reading correctly (cat_head is symmetric)
    cat_head(cr, P, t); cr.restore()
    cr.restore()
