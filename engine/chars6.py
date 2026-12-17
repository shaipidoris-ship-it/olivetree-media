"""Episode 06 cast: Lela the stork, dinner table, flat plates, tall glass jars, big bowl, soup steam. Alepou = fox5 from chars5."""
from chars5 import *

STORK = dict(body=hexc('#F6F1E7'), shadow=hexc('#DCD5C6'), black=hexc('#33303A'), sheen=hexc('#6A76A0'),
             beak=hexc('#D9532F'), leg=hexc('#D9532F'), iris=hexc('#6B4A2E'), scarf=hexc('#3E7CB1'), dot=hexc('#F2EBDA'))
SOUP = hexc('#E8B04A'); SOUP_HI = hexc('#F4CF7C'); PEA = hexc('#D9963A')
BEAK_L = 118.0     # head centre -> beak tip

def stork_tip(P, ):
    """World position of the beak tip for pose P."""
    hx, hy = P.get('head', (62, -372)); ha = P.get('ha', 0.12); s = P.get('s', 1); f = P.get('f', 1)
    return (P['x']+f*s*(hx+math.cos(ha)*BEAK_L), P['y']-P.get('hop', 0)+s*(hy+math.sin(ha)*BEAK_L))
def head_for_tip(x, y, f, s, tip, ha):
    """Head centre (local) so that the beak tip lands on world point `tip` with head angle ha."""
    return ((tip[0]-x)*f/s-math.cos(ha)*BEAK_L, (tip[1]-y)/s-math.sin(ha)*BEAK_L)

def stork(cr, P, t=0):
    """Lela. Origin = feet. f=1 faces right. Params: s, f, hop, legs [(thigh, shin)]*2, head (local centre), ha (head angle, + = beak down),
    mouth (beak opening), wing 0..1 (gesture), eye/look/happy/wide, brow, lean, carry (fn drawn at wing tip)."""
    c = STORK; s = P.get('s', 1.0)
    cr.save(); cr.translate(P['x'], P['y']-P.get('hop', 0)); cr.scale(s*P.get('f', 1), s)
    hip = (-6, -160); legs = P.get('legs', [(0.04, -0.04), (-0.05, 0.05)])
    for i in (1, 0):
        th, sh = legs[i]; col = c['leg'] if i == 0 else shade(c['leg'], 0.8)
        h0 = (hip[0]+(8 if i == 0 else -8), hip[1]); k = add(h0, vecd(th, 80)); a = add(k, vecd(th+sh, 80))
        for w, cc in ((14, OUT+(1,)), (8, col)):
            cr.move_to(*h0); cr.line_to(*k); cr.line_to(*a); stroke(cr, cc, w)
        for w, cc in ((12, OUT+(1,)), (6, col)):
            tilt = clamp(-(th+sh)*0.6, -0.6, 1.2)
            for d in (-10, 22):
                cr.move_to(*a); cr.line_to(a[0]+d*math.cos(tilt), a[1]+d*math.sin(tilt)*0.6); stroke(cr, cc, w)
        ell(cr, k[0], k[1], 7, 7); fill_stroke(cr, col, 3)
    lean = P.get('lean', 0.0)
    cr.save(); cr.translate(-6, -205); cr.rotate(lean-0.22)
    # tail
    cr.move_to(-48, -16); cr.line_to(-96, 4); cr.line_to(-88, 14); cr.line_to(-94, 24); cr.line_to(-44, 20); cr.close_path(); fill_stroke(cr, c['body'], 3.5)
    ell(cr, 0, 0, 66, 46); fill_stroke(cr, c['body'])
    cr.save(); ell(cr, 0, 0, 66, 46); cr.clip(); ell(cr, 4, 34, 60, 22); fill(cr, c['shadow']); cr.restore()
    cr.restore()
    # neck (thick curve from the chest to the head)
    nb = (34+lean*30, -222); hx, hy = P.get('head', (62, -372)); ha = P.get('ha', 0.12)
    n1 = (hx-math.cos(ha)*8, hy-math.sin(ha)*8)
    dist = math.hypot(n1[0]-nb[0], n1[1]-nb[1])
    c1 = (nb[0]+max(26, dist*0.35), nb[1]-20-dist*0.12); c2 = (n1[0]-math.cos(ha)*dist*0.30, n1[1]-math.sin(ha)*dist*0.30+dist*0.22*math.cos(ha))
    for w, cc in ((40, OUT+(1,)), (32, c['body'])):
        cr.move_to(*nb); cr.curve_to(*c1, *c2, *n1); stroke(cr, cc, w)
    ell(cr, nb[0]-6, nb[1]+10, 24, 26); fill(cr, c['body'])
    # wing (white shoulder, black flight feathers)
    wa = P.get('wing', 0.0)
    cr.save(); cr.translate(8, -222); cr.rotate(-0.12+lean)
    if wa > 0.02:   # raised like an arm
        cr.rotate(math.pi-2.3*wa-0.45 if False else -2.2*wa)
    cr.move_to(14, -10); cr.curve_to(-20, -26, -60, -10, -78, 12); cr.line_to(-112, 30); cr.line_to(-92, 34); cr.line_to(-102, 46); cr.line_to(-78, 44)
    cr.line_to(-82, 56); cr.curve_to(-40, 56, 10, 40, 14, -10); cr.close_path(); fill_stroke(cr, c['black'], 3.5)
    cr.move_to(16, -12); cr.curve_to(-20, -28, -56, -12, -70, 8); cr.curve_to(-50, 28, 6, 30, 16, -12); cr.close_path(); fill_stroke(cr, c['body'], 3)
    for k in range(3):
        cr.move_to(-70+k*18, 24+k*5); cr.line_to(-92+k*20, 36+k*5); stroke(cr, al(c['sheen'], 0.7), 2.5)
    if P.get('carry'): P['carry'](cr)
    cr.restore()
    # little blue neckerchief with white dots
    cr.save(); cr.translate(nb[0]+14, nb[1]-12); cr.rotate(0.25+lean)
    cr.move_to(-24, -10); cr.curve_to(-8, 4, 12, 4, 26, -6); cr.line_to(20, 8); cr.line_to(8, 36); cr.line_to(-14, 10); cr.close_path(); fill_stroke(cr, c['scarf'], 3)
    for dx, dy in ((-10, 4), (4, 8), (14, 2), (6, 20)): ell(cr, dx, dy, 2.6, 2.6); fill(cr, c['dot'])
    cr.restore()
    # head
    cr.save(); cr.translate(hx, hy); cr.rotate(ha)
    ob = clamp(P.get('mouth', 0.0))*0.30
    cr.save(); cr.translate(20, 5); cr.rotate(ob)
    cr.move_to(0, -4); cr.line_to(96, -1); cr.curve_to(60, 10, 20, 12, 0, 10); cr.close_path(); fill_stroke(cr, shade(c['beak'], 0.82), 3)
    cr.restore()
    cr.save(); cr.translate(20, 5); cr.rotate(-ob*0.35)
    cr.move_to(-2, -18); cr.curve_to(30, -14, 70, -6, 98, 0); cr.line_to(0, 2); cr.close_path(); fill_stroke(cr, c['beak'], 3)
    cr.move_to(14, -8); cr.line_to(30, -6); stroke(cr, OUT+(1,), 2.5)
    cr.restore()
    ell(cr, 0, 0, 30, 27); fill_stroke(cr, c['body'])
    for j in range(3):   # tuft
        cr.move_to(-18+j*5, -20-j*2); cr.line_to(-36+j*7, -32-j*4); stroke(cr, OUT+(1,), 3.5)
    ell(cr, -2, 11, 8, 5); fill(cr, (0.92, 0.62, 0.55, 0.55))
    P2 = dict(P); P2['lidcol'] = c['shadow']
    eye(cr, 6, -5, 11, 12, c['iris'], P2, ir=8)
    for j in (-1, 0, 1):    # lashes
        if P.get('eye', 1) > 0.4 and not P.get('happy'): cr.move_to(3+j*6, -17+abs(j)*2); cr.line_to(1+j*9, -23+abs(j)*3); stroke(cr, OUT+(1,), 2.5)
    if 'brow' in P: brow(cr, 6, -26, 20, P['brow'])
    cr.restore()
    cr.restore()

# ---------------- dinner things ----------------
def table(cr, x, gy, w=330, h=108, cloth=hexc('#F2EBDA'), band=hexc('#3E7CB1')):
    wood = hexc('#9C6E3A')
    for k in (-1, 1):
        cr.move_to(x+k*(w/2-60), gy-h+20); cr.line_to(x+k*(w/2-34), gy); cr.line_to(x+k*(w/2-52), gy); cr.line_to(x+k*(w/2-84), gy-h+20); cr.close_path(); fill_stroke(cr, wood)
    ell(cr, x, gy-h+6, w/2, 30); fill_stroke(cr, wood)
    # cloth with scalloped hem
    n = 11; cr.new_path(); cr.move_to(x-w/2+4, gy-h)
    for i in range(n):
        a0 = math.pi-math.pi*i/n; a1 = math.pi-math.pi*(i+1)/n; am = (a0+a1)/2
        cr.curve_to(x+math.cos(a0)*(w/2-4), gy-h+math.sin(a0)*26+34, x+math.cos(am)*(w/2-4), gy-h+math.sin(am)*26+46, x+math.cos(a1)*(w/2-4), gy-h+math.sin(a1)*26+22)
    cr.line_to(x+w/2-4, gy-h); cr.close_path(); fill_stroke(cr, cloth)
    ell(cr, x, gy-h, w/2-4, 26); fill_stroke(cr, cloth)
    ell(cr, x, gy-h, w/2-22, 19); stroke(cr, band, 4)

def steam(cr, x, y, t, k=1.0, s=1.0):
    for j in range(3):
        ph = (t*0.35+j/3) % 1; xx = x+(j-1)*16*s; a = 0.5*math.sin(math.pi*ph)*k
        y0 = y-ph*60*s
        cr.move_to(xx, y0); cr.curve_to(xx+12*s, y0-14*s, xx-12*s, y0-28*s, xx+4*s, y0-44*s); stroke(cr, (1, 1, 1, a), 6*s)

def plate(cr, x, y, w=64, full=1.0, t=0, ripple=0.0):
    """Flat plate; y = table surface. Soup is a thin film."""
    ell(cr, x, y-2, w, 14); fill_stroke(cr, hexc('#F6F1E7'), 3.5)
    ell(cr, x, y-5, w*0.80, 9); fill_stroke(cr, hexc('#CFE0EA'), 2)
    if full > 0.02:
        ell(cr, x, y-5, w*0.74*(0.25+0.75*full), 7.5*(0.3+0.7*full)); fill(cr, SOUP)
        ell(cr, x-w*0.2*full, y-7, w*0.25*full, 2.5); fill(cr, SOUP_HI)
        if ripple > 0:
            ph = (t*1.8) % 1; ell(cr, x, y-5, w*0.6*ph, 6*ph); stroke(cr, (1, 1, 1, 0.8*ripple*(1-ph)), 2.5)

JAR_H = 124
def _jar_path(cr):
    cr.move_to(-21, -JAR_H); cr.curve_to(-14, -JAR_H+8, -14, -JAR_H+20, -14, -JAR_H+34); cr.curve_to(-18, -82, -46, -74, -46, -46)
    cr.curve_to(-46, -20, -30, -6, -24, 0); cr.line_to(24, 0); cr.curve_to(30, -6, 46, -20, 46, -46)
    cr.curve_to(46, -74, 18, -82, 14, -JAR_H+34); cr.curve_to(14, -JAR_H+20, 14, -JAR_H+8, 21, -JAR_H); cr.close_path()
def jar(cr, x, y, full=1.0, rot=0.0, part='all'):
    """Tall narrow glass jar, soup visible inside. part: 'back' (glass+soup, behind a beak) / 'front' (outline and shine) / 'all'."""
    cr.save(); cr.translate(x, y); cr.rotate(rot)
    if part in ('all', 'back'):
        for k in (-1, 1):   # amphora handles
            for w, cc in ((13, OUT+(1,)), (7, hexc('#7FB4CF'))):
                cr.move_to(k*15, -JAR_H+12); cr.curve_to(k*42, -JAR_H+6, k*46, -JAR_H+34, k*38, -66); stroke(cr, cc, w)
        _jar_path(cr); fill(cr, (0.78, 0.90, 0.93, 0.72))
        cr.save(); _jar_path(cr); cr.clip(); cr.rotate(-rot*0.7)
        top = lerp(-6, -60, full)
        cr.rectangle(-60, top, 120, 100); fill(cr, SOUP); ell(cr, 0, top, 42, 5); fill(cr, SOUP_HI)
        r = random.Random(3)
        for _ in range(int(13*full)): ell(cr, r.uniform(-36, 36), r.uniform(top+12, -6), 5.5, 5); fill_stroke(cr, PEA, 1.5)
        cr.restore()
    if part in ('all', 'front'):
        cr.move_to(-32, -40); cr.curve_to(-33, -54, -26, -64, -18, -70); stroke(cr, (1, 1, 1, 0.75), 5)
        _jar_path(cr); stroke(cr, OUT+(1,), 4)
        ell(cr, 0, -JAR_H, 21, 5.5); fill(cr, (0.55, 0.70, 0.75, 0.5)); ell(cr, 0, -JAR_H, 21, 5.5); stroke(cr, OUT+(1,), 3.5)
        for yy, hw in ((-JAR_H+32, 15),):
            cr.move_to(-hw, yy); cr.line_to(hw, yy); stroke(cr, hexc('#3E7CB1'), 5)
    cr.restore()

def bowl(cr, x, y, s=1.0, full=1.0, t=0, ripple=0.0):
    """Big round bowl, just right for a fox. y = table surface."""
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-66, -42); cr.curve_to(-60, -6, -34, 2, 0, 2); cr.curve_to(34, 2, 60, -6, 66, -42); cr.close_path(); fill_stroke(cr, hexc('#B5582F'))
    for k in range(6):
        cr.move_to(-50+k*20-6, -18); cr.line_to(-50+k*20, -26); cr.line_to(-50+k*20+6, -18); stroke(cr, hexc('#F2EBDA'), 3)
    ell(cr, 0, -42, 66, 13); fill_stroke(cr, hexc('#C8733F'))
    if full > 0.02:
        ell(cr, 0, -41, 56, 9); fill(cr, SOUP); ell(cr, -16, -43, 18, 2.5); fill(cr, SOUP_HI)
        for dx, dy in ((-30, -40), (4, -38), (26, -42), (14, -44)): ell(cr, dx, dy, 4.5, 3); fill(cr, PEA)
        if ripple > 0:
            ph = (t*1.8) % 1; ell(cr, 0, -41, 50*ph, 8*ph); stroke(cr, (1, 1, 1, 0.8*ripple*(1-ph)), 2.5)
    cr.restore()

def tongue(L, a=1.2):
    """Returns a `bite` hook for fox5: a tongue of length L hanging/stretching at angle a (local head space)."""
    def f(cr, x, y):
        if L < 2: return
        ex, ey = x+math.cos(a)*L, y+math.sin(a)*L
        for w, cc in ((17, OUT+(1,)), (11, hexc('#E07C86'))):
            cr.move_to(x, y); cr.curve_to(x+math.cos(a-0.4)*L*0.4, y+math.sin(a-0.4)*L*0.4, x+math.cos(a-0.2)*L*0.8, y+math.sin(a-0.2)*L*0.8, ex, ey); stroke(cr, cc, w)
    return f

def tummy(cr, x, y, t, k):
    """Rumbly tummy squiggles."""
    for j, d in enumerate((-1, 1)):
        xx = x+d*64; cr.move_to(xx, y-24)
        for i in range(1, 7): cr.line_to(xx+6*math.sin(i*2.2+t*14+j), y-24+i*8)
        stroke(cr, (1, 1, 1, 0.8*k), 4)
