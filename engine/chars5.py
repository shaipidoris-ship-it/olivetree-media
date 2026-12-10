"""Episode 05 cast: Kora the crow, the cheese, and fox5 (Alepou with hold/bite hooks, no reed by default)."""
from chars import *

CROW = dict(body=hexc('#3A3848'), dark=hexc('#2C2A38'), sheen=hexc('#6A76A0'), belly=hexc('#4C4A60'),
            beak=hexc('#5E574F'), feet=hexc('#5A4A3E'), iris=hexc('#3B2A20'), bead=hexc('#3E9CC4'), bead2=hexc('#F2EBDA'))
def al(c, a): return tuple(c[:3])+(a,)
CHEESE = dict(body=hexc('#F2C94C'), rind=hexc('#E3A946'), hole=hexc('#D39A2E'))

def cheese(cr, x, y, s=1.0, rot=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    cr.move_to(-22, 10); cr.line_to(24, 10); cr.line_to(-16, -14); cr.close_path(); fill_stroke(cr, CHEESE['body'], 3)
    cr.move_to(-22, 10); cr.line_to(24, 10); stroke(cr, CHEESE['rind'], 4)
    for hx, hy, r in ((-8, 2, 3.5), (6, 5, 2.5), (-14, -4, 2.2)):
        ell(cr, hx, hy, r, r*0.8); fill(cr, CHEESE['hole'])
    cr.restore()

def _wing(cr, c, ang, scale=1.0, col=None):
    cr.save(); cr.rotate(ang); cr.scale(scale, scale)
    cr.move_to(0, -6); cr.curve_to(-30, -50, -80, -96, -132, -112)
    for (a, b) in ((-122, -96), (-136, -90), (-118, -76), (-128, -64), (-106, -56), (-112, -42), (-88, -38)):
        cr.line_to(a, b)
    cr.curve_to(-60, -24, -24, 2, 0, 12); cr.close_path(); fill_stroke(cr, col or c['dark'], 3.5)
    for k in range(3):
        cr.move_to(-40-k*22, -30-k*10); cr.line_to(-70-k*18, -60-k*12); stroke(cr, al(c['sheen'], 0.6), 2.5)
    cr.restore()

def crow(cr, P, t=0):
    """Kora. Origin = feet (perched). Params: s, f, puff 0..1, fly 0/1, flap 0..1 (wing up), tilt, lean, mouth (beak open),
    hum (closed-beak hum bob), cheese (in beak), eye/look/happy/wide, brow, hop, legs_tuck 0..1."""
    c = CROW; s = P.get('s', 1.0)
    cr.save(); cr.translate(P['x'], P['y']-P.get('hop', 0)); cr.scale(s*P.get('f', 1), s)
    puff = P.get('puff', 0.0); hum = P.get('hum', 0.0); fly = P.get('fly', 0); fl = P.get('flap', 0.5)
    tuck = P.get('legs_tuck', 1.0 if fly else 0.0)
    # legs
    for k in (-8, 10):
        cr.move_to(k, -30); cr.line_to(k+12*tuck, -6-14*tuck); stroke(cr, c['feet'], 5)
        if tuck < 0.5:
            for d in (-9, 0, 10):
                cr.move_to(k, -2); cr.line_to(k+d, 2); stroke(cr, c['feet'], 4)
    # far wing (flying)
    if fly:
        cr.save(); cr.translate(2, -86); _wing(cr, c, -0.25-1.1*fl+0.5, 0.95, shade(c['dark'], 0.8)); cr.restore()
    # tail
    cr.save(); cr.translate(-36, -56); cr.rotate(P.get('tailr', 0.0)+0.08*math.sin(t*1.7))
    cr.move_to(0, -14); cr.line_to(-80, 0); cr.line_to(-88, 12); cr.line_to(-80, 20); cr.line_to(-84, 28); cr.line_to(-70, 30); cr.line_to(0, 14); cr.close_path()
    fill_stroke(cr, c['dark'], 3.5)
    cr.move_to(-14, 0); cr.line_to(-70, 12); stroke(cr, al(c['sheen'], 0.5), 2.5)
    cr.restore()
    # body
    lean = P.get('lean', 0.0)
    cr.save(); cr.translate(0, -66); cr.rotate(lean-0.22); k = 1+0.14*puff+0.03*hum; cr.scale(k, k)
    if puff > 0.05:   # fluffed-up feather tufts round the edge
        for j in range(16):
            a = j/16*2*math.pi; x, y = math.cos(a)*56, math.sin(a)*42
            cr.move_to(x*0.92, y*0.92); cr.line_to(x*(1+0.16*puff), y*(1+0.18*puff)); cr.line_to(x*0.92+math.cos(a+1.5)*8, y*0.92+math.sin(a+1.5)*8)
            cr.close_path(); fill_stroke(cr, c['body'], 2.5)
    ell(cr, 0, 0, 56, 42); fill_stroke(cr, c['body'])
    cr.save(); ell(cr, 0, 0, 56, 42); cr.clip()
    ell(cr, 18, 14, 36, 24); fill(cr, c['belly'])
    cr.new_path(); cr.arc(-6, 6, 40, math.pi*1.15, math.pi*1.6); stroke(cr, al(c['sheen'], 0.7), 5)
    cr.restore()
    cr.restore()
    # near wing
    if fly:
        cr.save(); cr.translate(-2, -82); _wing(cr, c, -0.25-1.1*fl+0.3, 1.0); cr.restore()
    else:
        wa = P.get('wing', 0.0)   # 0 folded, >0 lifted a little (gesture)
        cr.save(); cr.translate(-6, -70); cr.rotate(0.18-0.9*wa)
        cr.move_to(36, -18); cr.curve_to(10, -30, -40, -24, -62, 6); cr.line_to(-48, 2); cr.line_to(-56, 16); cr.line_to(-38, 10)
        cr.curve_to(-10, 20, 26, 16, 36, -18); cr.close_path(); fill_stroke(cr, c['dark'], 3.5)
        cr.move_to(20, -14); cr.curve_to(0, -18, -26, -12, -44, 2); stroke(cr, al(c['sheen'], 0.6), 2.5)
        cr.restore()
    # head
    tilt = P.get('tilt', 0.0)
    hx, hy = 40+6*puff, -116-6*puff-3*hum
    # bead necklace (blue and white, like the beads on Greek doors)
    cr.save(); cr.translate(hx-10, hy+26); cr.rotate(-0.25)
    for j in range(7):
        a = math.pi*(0.15+0.7*j/6); x, y = math.cos(a)*26, math.sin(a)*10
        ell(cr, x, y, 5, 5); fill_stroke(cr, c['bead'] if j != 3 else c['bead2'], 2)
    cr.restore()
    cr.save(); cr.translate(hx, hy); cr.rotate(tilt)
    ell(cr, 0, 0, 33, 31); fill_stroke(cr, c['body'])
    cr.new_path(); cr.arc(-2, 2, 24, math.pi*1.1, math.pi*1.55); stroke(cr, al(c['sheen'], 0.7), 4.5)
    ob = clamp(P.get('mouth', 0.0))*0.75
    # lower beak (hinged)
    cr.save(); cr.translate(24, 6); cr.rotate(ob)
    cr.move_to(0, -2); cr.curve_to(14, 0, 30, 2, 40, 4); cr.curve_to(28, 10, 12, 12, 0, 10); cr.close_path(); fill_stroke(cr, shade(c['beak'], 0.85), 3)
    if ob > 0.15:
        cr.move_to(4, 0); cr.curve_to(14, 2, 24, 3, 30, 4); stroke(cr, hexc('#D9727A'), 4)
    cr.restore()
    if P.get('cheese'):
        cheese(cr, 50, 12, 1.35, 0.1)
    # upper beak
    cr.save(); cr.translate(24, 6); cr.rotate(-ob*0.35)
    cr.move_to(-2, -16); cr.curve_to(20, -16, 40, -8, 50, 2); cr.curve_to(36, 2, 16, 0, -2, 2); cr.close_path(); fill_stroke(cr, c['beak'], 3)
    ell(cr, 10, -8, 2.5, 1.6); fill(cr, (0.08, 0.06, 0.05, 1))
    cr.restore()
    P2 = dict(P); P2['lidcol'] = c['body']
    eye(cr, 4, -6, 11, 12, c['iris'], P2, ir=8)
    if 'brow' in P: brow(cr, 4, -22, 20, P['brow'])
    cr.restore()
    cr.restore()
def fox5(cr, P, t=0):
    c = FOX
    cr.save(); cr.translate(P['x'], P['y']); cr.scale(P.get('s', 1)*P.get('f', 1), P.get('s', 1))
    lean = P.get('lean', 0)
    hip = (0, -128)
    # tail
    tw = P.get('tail', 0)+math.sin(t*2.5)*0.08
    cr.save(); cr.translate(-26, -100); cr.rotate(-0.9+tw)
    cr.move_to(0, 0); cr.curve_to(-30, -60, -90, -150, -20, -200); cr.curve_to(40, -150, 30, -60, 14, 0); cr.close_path()
    fill_stroke(cr, c['fur'])
    cr.move_to(-40, -168); cr.curve_to(-30, -190, -16, -202, -20, -200); cr.curve_to(10, -185, 20, -170, 18, -160); cr.curve_to(0, -150, -20, -150, -40, -168)
    fill(cr, c['white']); cr.restore()
    legs = P.get('legs', [(0.08, -0.08), (-0.08, 0.05)])
    for i in (1, 0):
        th, sh = legs[i]; k = add(hip, vecd(th, 62)); a = add(k, vecd(th+sh, 62))
        col = c['dark'] if i == 0 else shade(c['dark'], 0.75)
        capsule(cr, hip, k, 26, col); capsule(cr, k, a, 20, col); ell(cr, a[0]+12, a[1]-4, 18, 9); fill_stroke(cr, col)
    neck = add(hip, vec(lean, 118)); sho = add(hip, vec(lean, 98))
    arms = P.get('arms', [(0.2, -0.4), (0.1, -0.3)])
    def arm(i, col):
        sa, ea = arms[i]; e = add(sho, vecd(lean+sa, 46)); h = add(e, vecd(lean+sa+ea, 44))
        capsule(cr, sho, e, 18, col); capsule(cr, e, h, 16, col); ell(cr, h[0], h[1], 10, 9); fill_stroke(cr, c['dark']); return h, lean+sa+ea
    arm(1, shade(c['fur'], 0.8))
    mid = add(hip, vec(lean, 58)); ell(cr, mid[0], mid[1], 44, 72, lean); fill_stroke(cr, c['fur'])
    cr.save(); ell(cr, mid[0], mid[1], 44, 72, lean); cr.clip(); ell(cr, mid[0]+18, mid[1]-14, 26, 56, lean); fill(cr, c['white']); cr.restore()
    # cloak over far (left) shoulder, draped across back
    cr.save(); cr.translate(*sho); cr.rotate(lean)
    cr.move_to(-30, -14); cr.curve_to(20, -24, 40, -8, 30, 10); cr.curve_to(10, 40, -30, 80, -56, 96)
    cr.curve_to(-60, 50, -52, 10, -30, -14); fill_stroke(cr, c['cloak'], 3.5)
    ell(cr, 22, 0, 9, 9); fill_stroke(cr, c['pin'], 3)
    cr.restore()
    hc = add(neck, vec(lean*0.5+P.get('hd', 0), 44))
    cr.save(); cr.translate(*hc); cr.rotate(lean*0.4+P.get('hd', 0))
    for i, bx in enumerate((-22, 6)):
        cr.move_to(bx-16, -26); cr.line_to(bx+2, -82+P.get('earl', 0)*10); cr.line_to(bx+20, -24); cr.close_path()
        fill_stroke(cr, c['fur'] if i else shade(c['fur'], 0.85))
        cr.move_to(bx-6, -32); cr.line_to(bx+2, -66); cr.line_to(bx+10, -30); cr.close_path(); fill(cr, c['dark'])
    cr.move_to(-46, -6); cr.curve_to(-46, -46, 10, -50, 30, -20); cr.line_to(84, 8); cr.curve_to(70, 26, 30, 34, -10, 34)
    cr.curve_to(-40, 32, -48, 16, -46, -6); fill_stroke(cr, c['fur'])
    cr.move_to(10, 30); cr.curve_to(40, 26, 70, 22, 84, 8); cr.line_to(20, 10); cr.close_path(); fill(cr, c['white'])
    cr.move_to(-46, 4); cr.curve_to(-50, 30, -30, 36, -16, 34); cr.line_to(-20, 10); cr.close_path(); fill(cr, c['white'])
    ell(cr, 84, 6, 9, 7); fill(cr, (0.08, 0.06, 0.05, 1))
    P2 = dict(P); P2['lidcol'] = c['fur']
    eye(cr, 14, -10, 11, 9, c['eye'], P2, ir=7)
    brow(cr, 14, -26, 22, P.get('brow', 0))
    mouth(cr, 58, 22, 22, P.get('mouth', 0), P.get('smile', 0.8))
    if P.get('bite'): P['bite'](cr, 66, 22)
    cr.restore()
    hp, ang = arm(0, c['fur'])
    if P.get('hold'): P['hold'](cr, hp[0], hp[1])
    if P.get('reed', True):
        ra = P.get('reed_a', ang)
        a = add(hp, vecd(ra+math.pi, 40)); b = add(hp, vecd(ra+math.pi, -170))
        cr.move_to(*a); cr.line_to(*b); stroke(cr, hexc('#9C8A3E'), 6)
        if P.get('flag'):
            cr.move_to(*b); cr.line_to(b[0]+40, b[1]+8); cr.line_to(b[0]+4, b[1]+28); cr.close_path(); fill_stroke(cr, hexc('#B8432F'), 2.5)
    cr.restore()

