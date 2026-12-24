"""Episode 7 locations (mouse's-eye view):
   'roots'  — Elia's home: a round door in the roots of an old olive tree, meadow flowers, flat-stone table.
   'street' — the white town at night; Fotis's house with the big blue door (characters small).
   'table'  — on top of the dining table in the town house: the feast, a big candle, window onto the harbour.
   'floor'  — down on the tiles: skirting board with the little mouse hole, giant table leg.
   Adds the 'candle' time of day (warm indoor night)."""
import bgs, bgs2, bgs4, engine
from bgs import *
from bgs4 import _blade, _poppy, _daisy, _wheat

bgs.SKY['candle'] = bgs.SKY['night']
bgs.TINT['candle'] = (0.86, 0.74, 0.62)
engine.GRADE['candle'] = (1.0, 0.55, 0.25, 0.07)

R_GY = 1000
R_DOOR = (930, R_GY-150); R_DOOR_R = 140
R_TABLE = 1720                     # flat stone table (top at R_GY-96)
R_TTOP = R_GY-96

def _arch(cr, cx, base, w, h):
    cr.move_to(cx-w, base); cr.line_to(cx-w, base-h+w); cr.arc(cx, base-h+w, w, math.pi, 2*math.pi); cr.line_to(cx+w, base); cr.close_path()
R_BASE = R_GY-24; R_H = 340
def r_door(cr, open_k, tod, warm=1.0):
    dx = R_DOOR[0]; r = R_DOOR_R
    _arch(cr, dx, R_BASE, r, R_H); fill(cr, (0.12, 0.07, 0.04, 1))
    if open_k > 0:
        glow(cr, dx, R_BASE-140, r*2.2, (1, 0.7, 0.3), 0.5*open_k*warm)
        _arch(cr, dx, R_BASE, r, R_H); fill(cr, (1, 0.72, 0.35, 0.8*open_k*warm))
    w = r*(1-0.85*open_k); cx = dx-r+w
    cr.save(); cr.translate(cx, 0); cr.scale(w/r, 1); _arch(cr, 0, R_BASE, r, R_H); cr.restore(); fill_stroke(cr, H_('#5E8A9C', tod), 4.5)
    if w > 14:
        cr.save(); cr.translate(cx, 0); cr.scale(w/r, 1); _arch(cr, 0, R_BASE, r, R_H); cr.restore(); cr.save(); cr.clip()
        for k in range(-3, 4): cr.move_to(cx+k*w*0.3, R_BASE-R_H); cr.line_to(cx+k*w*0.3, R_BASE)
        stroke(cr, H_('#467080', tod, 0.7), 3.5); cr.restore()
        wy = R_BASE-R_H+r
        ell(cr, cx, wy, w*0.32, 30); fill_stroke(cr, (1, 0.8, 0.45, 1) if warm else H_('#2B3A4A', tod), 3.5)
        cr.move_to(cx, wy-30); cr.line_to(cx, wy+30); cr.move_to(cx-w*0.32, wy); cr.line_to(cx+w*0.32, wy); stroke(cr, OUT+(1,), 3)
        ell(cr, cx+w*0.62, R_BASE-140, 9, 9); fill_stroke(cr, H_('#C9963B', tod), 3)

def L_roots():
    Wd, Hd = 3000, 1300; GY = R_GY
    def back(cr, tod):
        sky(cr, Wd, Hd, tod, horizon=760); rnd = random.Random(701)
        hills(cr, Wd, 640, 160, H_('#93A4AC', tod), 7, 90)
        hills(cr, Wd, 720, 120, H_('#8FA066', tod), 19, 70)
        for i in range(9):
            x = 260+i*330+rnd.uniform(-60, 60); y = 690+rnd.uniform(-20, 20)
            cr.rectangle(x, y-24, 38, 24); fill(cr, H_('#EDE5D5', tod)); cr.move_to(x-4, y-24); cr.line_to(x+19, y-36); cr.line_to(x+42, y-24); cr.close_path(); fill(cr, H_('#C8643B', tod))
        for i in range(24): olive_tree_small(cr, rnd.uniform(0, Wd), 760+rnd.uniform(0, 30), 0.55, tod, rnd)
    def main(cr, tod):
        rnd = random.Random(702)
        ground(cr, Wd, 860, Hd, ['#C2B06C', '#8E7C46'], tod, 703, 900)
        # back meadow layer of grass
        for _ in range(240):
            x = rnd.uniform(0, Wd); h = rnd.uniform(120, 300)
            _blade(cr, x, 900, h, rnd.uniform(-60, 60), rnd.uniform(10, 18), H_(rnd.choice(['#7E9A4A', '#6E8B3D', '#93A85A']), tod, 0.9))
        for x in (1500, 2300, 2700, 2950): _wheat(cr, x, 905, rnd.uniform(380, 520), tod, rnd, 'summer')
        for x in (1350, 2150, 2550): _poppy(cr, x, 910, rnd.uniform(380, 560), tod, rnd, 'summer')
        for x in (2050, 2420, 2850): _daisy(cr, x, 915, rnd.uniform(200, 300), tod, rnd)
        # the old olive trunk and its roots
        bark = H_('#6E5A46', tod); bark2 = H_('#857058', tod); dk = H_('#4E3E30', tod)
        cr.move_to(320, GY+20); cr.curve_to(420, GY-60, 470, GY-220, 500, GY-420); cr.curve_to(530, GY-640, 440, GY-860, 470, -40)
        cr.line_to(1420, -40); cr.curve_to(1390, GY-860, 1330, GY-640, 1360, GY-420); cr.curve_to(1390, GY-220, 1460, GY-60, 1600, GY+20); cr.close_path()
        fill_stroke(cr, bark, 6)
        cr.save(); cr.move_to(320, GY+20); cr.curve_to(420, GY-60, 470, GY-220, 500, GY-420); cr.curve_to(530, GY-640, 440, GY-860, 470, -40)
        cr.line_to(1420, -40); cr.curve_to(1390, GY-860, 1330, GY-640, 1360, GY-420); cr.curve_to(1390, GY-220, 1460, GY-60, 1600, GY+20); cr.close_path(); cr.clip()
        for k in range(16):   # bark grooves
            x = 520+k*56+rnd.uniform(-10, 10)
            cr.move_to(x, -40); cr.curve_to(x+rnd.uniform(-40, 40), 300, x+rnd.uniform(-50, 50), 600, x+rnd.uniform(-30, 30)*2, GY); stroke(cr, dk, rnd.uniform(4, 9))
        dabs(cr, rnd, 440, 0, 1440, GY, bark2, 260, 10, 40, 0.3)
        cr.restore()
        for x0, x1, h in ((330, 30, 70), (1590, 1950, 60), (1450, 1700, 110), (520, 220, 120)):   # roots reaching out
            cr.move_to(x0, GY-h); cr.curve_to(lerp(x0, x1, 0.4), GY-h-30, lerp(x0, x1, 0.7), GY-20, x1, GY+18)
            cr.line_to(x1+(30 if x1 > x0 else -30), GY+24); cr.curve_to(lerp(x0, x1, 0.7), GY+20, lerp(x0, x1, 0.4), GY+10, x0, GY+10); cr.close_path(); fill_stroke(cr, bark, 5)
        # door frame of little stones, step, window, lantern
        dx = R_DOOR[0]; acy = R_BASE-R_H+R_DOOR_R
        _arch(cr, dx, R_BASE, R_DOOR_R+30, R_H+30); fill_stroke(cr, H_('#4E3E30', tod), 4)
        for k in range(15):
            a = math.pi+k*math.pi/14; ell(cr, dx+math.cos(a)*(R_DOOR_R+18), acy+math.sin(a)*(R_DOOR_R+18), 20, 15, a); fill_stroke(cr, H_('#C9BEA8', tod), 3.5)
        for sd in (-1, 1):
            for k in range(4): ell(cr, dx+sd*(R_DOOR_R+18), acy+30+k*48, 15, 20); fill_stroke(cr, H_('#C9BEA8', tod), 3.5)
        _arch(cr, dx, R_BASE, R_DOOR_R, R_H); fill(cr, (0.12, 0.07, 0.04, 1))
        rrect(cr, dx-180, GY-26, 360, 34, 12); fill_stroke(cr, H_('#C9BEA8', tod), 4)
        wx, wy = 1240, GY-330
        ell(cr, wx, wy, 62, 62); fill_stroke(cr, H_('#C9BEA8', tod), 4); ell(cr, wx, wy, 46, 46); fill(cr, (1, 0.83, 0.45, 1) if tod in ('night', 'blue', 'sunset', 'late') else H_('#2B3A4A', tod))
        cr.move_to(wx-46, wy); cr.line_to(wx+46, wy); cr.move_to(wx, wy-46); cr.line_to(wx, wy+46); stroke(cr, H_('#5E8A9C', tod), 7)
        rrect(cr, wx-70, wy+56, 140, 22, 6); fill_stroke(cr, H_('#8A5A2E', tod), 3.5)
        for k in range(5): ell(cr, wx-48+k*24, wy+44, 13, 11); fill_stroke(cr, H_('#D93A2B' if k % 2 else '#E8B53C', tod), 2.5)
        # path of pebbles to the right
        for k in range(10): ell(cr, 1180+k*150+rnd.uniform(-15, 15), GY+28+rnd.uniform(-8, 8), 50, 14); fill_stroke(cr, H_('#CFC0A4', tod), 3)
        # flat stone table on two pebbles, acorn-cup stools
        tx = R_TABLE
        for sx in (-70, 70): ell(cr, tx+sx, GY-34, 38, 34); fill_stroke(cr, H_('#A89A88', tod), 4)
        cr.move_to(tx-180, GY-70); cr.curve_to(tx-190, GY-110, tx-90, GY-118, tx, GY-112); cr.curve_to(tx+100, GY-118, tx+190, GY-110, tx+180, GY-70); cr.curve_to(tx+100, GY-58, tx-100, GY-58, tx-180, GY-70); cr.close_path()
        fill_stroke(cr, H_('#BDB3A2', tod), 4.5); ell(cr, tx-40, GY-100, 90, 10); fill(cr, H_('#D6CDBA', tod, 0.7))
        cr.move_to(tx-170, GY-80); cr.line_to(tx-170, GY-60); cr.move_to(tx+170, GY-80); cr.line_to(tx+170, GY-60); stroke(cr, OUT+(1,), 2)
        for _ in range(240):
            x, y = rnd.uniform(0, Wd), rnd.uniform(1030, Hd); cr.move_to(x, y); cr.line_to(x+rnd.uniform(-6, 6), y-rnd.uniform(14, 30)); stroke(cr, H_('#7E8C4A', tod, 0.7), 3)
    def fg(cr, tod):
        rnd = random.Random(704)
        for x in range(-40, Wd+200, 150):
            for k in range(4):
                _blade(cr, x+k*14+rnd.uniform(-10, 10), Hd+10, rnd.uniform(90, 170), rnd.uniform(-50, 50), 16, H_('#5E7A33', tod))
    return dict(size=(Wd, Hd), layers=dict(back=back, main=main, fg=fg), ref=(1500, 650), gy=GY)

# ---------------- the town street at night ----------------
S_GY = 1080
S_DOOR = 2560                       # centre of the big blue door; gap under it at S_GY-40..S_GY
def s_door_front(cr, tod='night'):
    """Front of the big blue door, drawn over the mice so they vanish under it."""
    x0, x1, top = S_DOOR-170, S_DOOR+170, S_GY-560
    cr.move_to(x0, S_GY-44); cr.line_to(x0, top+170); cr.curve_to(x0, top-20, x1, top-20, x1, top+170); cr.line_to(x1, S_GY-44); cr.close_path(); fill_stroke(cr, H_('#2F6CA8', tod), 5)
    for k in (-1, 1):
        rrect(cr, S_DOOR+k*85-60, top+150, 120, 150, 10); fill_stroke(cr, H_('#3A7DBE', tod), 4)
        rrect(cr, S_DOOR+k*85-60, top+340, 120, 140, 10); fill_stroke(cr, H_('#3A7DBE', tod), 4)
    cr.move_to(S_DOOR, top+30); cr.line_to(S_DOOR, S_GY-44); stroke(cr, OUT+(1,), 4)
    ell(cr, S_DOOR+40, top+320, 13, 13); fill_stroke(cr, H_('#E8B53C', tod), 3.5); ell(cr, S_DOOR-40, top+320, 13, 13); fill_stroke(cr, H_('#E8B53C', tod), 3.5)

def L_street():
    Wd, Hd = 3400, 1300; GY = S_GY
    def back(cr, tod):
        sky(cr, Wd, Hd, tod, horizon=700); rnd = random.Random(711)
        hills(cr, Wd, 600, 110, H_('#5A6A92', tod), 9, 90)
        cr.rectangle(0, 640, Wd, 200); fill(cr, H_('#2C4C82', tod))
        for _ in range(90):
            x, y = rnd.uniform(0, Wd), rnd.uniform(650, 760); cr.move_to(x, y); cr.line_to(x+rnd.uniform(20, 50), y); stroke(cr, (1, 0.85, 0.5, 0.35), 3)
        for i in range(30):   # town climbing the hill, lit windows
            x = i*120+rnd.uniform(-20, 20); y = 640-rnd.uniform(0, 90); house(cr, x, y, 100, 64, tod, rnd)
            if rnd.random() < 0.7: cr.rectangle(x+20, y-40, 12, 14); fill(cr, (1, 0.82, 0.45, 0.95))
        x, y, r = 2900, 150, 50; glow(cr, x, y, 160, (1, 0.97, 0.8), 0.4); ell(cr, x, y, r, r); fill(cr, (1, 0.97, 0.86, 1))
    def main(cr, tod):
        rnd = random.Random(712)
        # cobbled street
        cr.rectangle(0, 980, Wd, Hd); fill(cr, H_('#B8AE9C', tod))
        for row in range(9):
            y = 990+row*34; h = 30
            x = -rnd.uniform(0, 60)
            while x < Wd:
                w = rnd.uniform(50, 90); rrect(cr, x+3, y, w-6, h-4, 10); cr.set_source_rgba(*H_('#D6CDBA', tod, 0.7)); cr.fill_preserve(); cr.set_source_rgba(*H_('#8E8574', tod, 0.8)); cr.set_line_width(2.5); cr.stroke(); x += w
        # house fronts
        fronts = [(-40, 640, '#F3EDE1'), (600, 700, '#F6F1E7'), (1300, 620, '#EFE6D6'), (1920, 520, '#F3EDE1'), (2240, 640, '#F8F4EA'), (2880, 600, '#F3EDE1')]
        for i, (x, w, col) in enumerate(fronts):
            top = 240+(i % 3)*60
            cr.rectangle(x, top, w, 980-top); fill_stroke(cr, H_(col, tod), 5)
            dabs(cr, rnd, x, top, x+w, 970, H_('#E2D8C4', tod), 120, 12, 40, 0.25)
            rrect(cr, x-10, top-26, w+20, 30, 6); fill_stroke(cr, H_('#FBF7EE', tod), 4)
            if i != 4:
                for wx in (x+90, x+w-200):
                    lit = rnd.random() < 0.75
                    rrect(cr, wx, top+120, 110, 150, 6); fill_stroke(cr, (1, 0.82, 0.45, 1) if lit else H_('#2B3A4A', tod), 4)
                    if lit: glow(cr, wx+55, top+195, 160, (1, 0.75, 0.4), 0.25)
                    cr.move_to(wx+55, top+120); cr.line_to(wx+55, top+270); stroke(cr, H_('#3E7CB1', tod), 6)
                    for k in (-1, 1): rrect(cr, wx+(110 if k > 0 else -36), top+116, 36, 158, 4); fill_stroke(cr, H_('#3E7CB1', tod), 3.5)
                rrect(cr, x+w/2-80, 640, 160, 340, 70); fill_stroke(cr, H_(rnd.choice(['#3E7CB1', '#5E8A9C', '#B8432F']), tod), 5)
            bougainvillea(cr, x+w-30, top+40, 120, tod, rnd)
        # Fotis's house: steps, lanterns, pots; the blue door itself is drawn over the cast
        x0 = S_DOOR-230
        rrect(cr, x0, GY-560-60, 460, 620, 40); fill(cr, H_('#E2D8C4', tod))
        cr.rectangle(S_DOOR-170, GY-480, 340, 440); fill(cr, (0.1, 0.07, 0.05, 1))
        cr.rectangle(S_DOOR-170, GY-44, 340, 44); fill(cr, (0.95, 0.7, 0.35, 1)); glow(cr, S_DOOR, GY-20, 220, (1, 0.7, 0.35), 0.4)
        for k in (-1, 1):
            lx = S_DOOR+k*300; ly = GY-560
            glow(cr, lx, ly, 200, (1, 0.72, 0.35), 0.5)
            cr.move_to(lx, ly-70); cr.line_to(lx, ly-40); stroke(cr, OUT+(1,), 4)
            rrect(cr, lx-28, ly-44, 56, 80, 10); fill_stroke(cr, (1, 0.82, 0.45, 1), 4)
            bgs6pot(cr, S_DOOR+k*330, GY, 1.3, tod, rnd, '#D9462F' if k < 0 else '#C2357A')
        for k in range(10):  # cats-eye glints in the cobbles? no: little lamp reflections
            ell(cr, 300+k*330, 1150, 40, 6); fill(cr, (1, 0.8, 0.45, 0.18))
    def fg(cr, tod): pass
    return dict(size=(Wd, Hd), layers=dict(back=back, main=main, fg=fg), ref=(1700, 650), gy=GY)

def bgs6pot(cr, x, y, s, tod, rnd, flower):
    import bgs6
    bgs6.pot(cr, x, y, s, tod, rnd, flower)

# ---------------- on the dining table ----------------
T_GY = 980                          # where the mice stand on the cloth
T_BACK = 860                        # back edge of the table (Zuzu rises behind it)
T_LEFT = 300                        # cloth drops away to the left of this
CAKE, CHEESE, GRAPES, FIGS, CANDLE = (1520, T_GY-10), (2230, T_GY-20), (980, T_GY-30), (1170, T_GY), (660, T_GY-60)

def L_table():
    Wd, Hd = 2800, 1250; GY = T_GY
    def back(cr, tod):
        rnd = random.Random(721)
        g = cairo.LinearGradient(0, 0, 0, Hd); g.add_color_stop_rgb(0, *H_('#E9D3A8', tod)[:3]); g.add_color_stop_rgb(1, *H_('#C9A878', tod)[:3]); cr.set_source(g); cr.paint()
        dabs(cr, rnd, 0, 0, Wd, Hd, H_('#D9BE8E', tod), 300, 20, 60, 0.25)
        for k in range(0, Wd, 120):   # wallpaper sprigs
            for j in range(0, 900, 140):
                x = k+(60 if (j//140) % 2 else 0); y = j+40
                ell(cr, x, y, 7, 14, 0.5); fill(cr, H_('#B79A6E', tod, 0.6)); ell(cr, x+12, y+4, 7, 14, -0.5); fill(cr, H_('#B79A6E', tod, 0.6))
        # tall window onto the harbour
        wx0, wx1, wy0, wy1 = 1200, 1900, 60, 820
        cr.rectangle(wx0, wy0, wx1-wx0, wy1-wy0); cr.save(); cr.clip()
        g = cairo.LinearGradient(0, wy0, 0, wy1); g.add_color_stop_rgb(0, *hexc('#0F1433')[:3]); g.add_color_stop_rgb(1, *hexc('#3A3F78')[:3]); cr.set_source(g); cr.paint()
        r2 = random.Random(5)
        for _ in range(80): ell(cr, r2.uniform(wx0, wx1), r2.uniform(wy0, 500), 1.8, 1.8); fill(cr, (1, 1, 0.9, r2.uniform(0.3, 0.9)))
        glow(cr, 1720, 200, 140, (1, 0.97, 0.8), 0.4); ell(cr, 1720, 200, 44, 44); fill(cr, (1, 0.97, 0.86, 1))
        cr.rectangle(wx0, 600, wx1-wx0, 300); fill(cr, hexc('#24406E'))
        for _ in range(40):
            x, y = r2.uniform(wx0, wx1), r2.uniform(610, 800); cr.move_to(x, y); cr.line_to(x+r2.uniform(15, 40), y); stroke(cr, (1, 0.85, 0.5, 0.4), 3)
        for i in range(10):
            x = wx0+i*75; y = 600-r2.uniform(0, 70); cr.rectangle(x, y-50, 64, 50); fill(cr, hexc('#5A6390'))
            if r2.random() < 0.7: cr.rectangle(x+20, y-34, 12, 12); fill(cr, (1, 0.82, 0.45, 1))
        cr.restore()
        cr.rectangle(wx0, wy0, wx1-wx0, wy1-wy0); stroke(cr, OUT+(1,), 5)
        for k in (1, 2): cr.move_to(wx0+(wx1-wx0)*k/3, wy0); cr.line_to(wx0+(wx1-wx0)*k/3, wy1)
        cr.move_to(wx0, 380); cr.line_to(wx1, 380); stroke(cr, H_('#F3EDE1', tod), 14)
        cr.rectangle(wx0, wy0, wx1-wx0, wy1-wy0); stroke(cr, H_('#F3EDE1', tod), 22)
        for sd, x in ((-1, wx0), (1, wx1)):   # curtains
            cr.move_to(x-sd*20, 20); cr.curve_to(x+sd*80, 200, x+sd*40, 600, x+sd*120, 880); cr.line_to(x+sd*260, 880); cr.curve_to(x+sd*240, 500, x+sd*220, 200, x+sd*240, 20); cr.close_path(); fill_stroke(cr, H_('#B8432F', tod), 5)
            for k in range(3): cr.move_to(x+sd*(80+k*50), 40); cr.curve_to(x+sd*(100+k*50), 300, x+sd*(90+k*50), 600, x+sd*(150+k*40), 870); stroke(cr, H_('#8E3022', tod), 5)
        cr.rectangle(1100, 0, 900, 24); fill_stroke(cr, H_('#8A5A2E', tod), 4)
        # picture frame and a plate shelf
        rrect(cr, 300, 160, 360, 270, 10); fill_stroke(cr, H_('#C9963B', tod), 5); cr.rectangle(326, 186, 308, 218); fill(cr, H_('#7FB4CF', tod))
        hills(cr, 0, 0, 0, (0, 0, 0, 0), 1) if False else None
        cr.move_to(326, 360); cr.curve_to(420, 300, 520, 340, 634, 300); cr.line_to(634, 404); cr.line_to(326, 404); cr.close_path(); fill(cr, H_('#7E9A4A', tod))
        cr.move_to(480, 330); cr.line_to(480, 270); stroke(cr, H_('#5A4636', tod), 8); ell(cr, 480, 255, 40, 28); fill(cr, H_('#55693A', tod))
        rrect(cr, 2150, 380, 520, 26, 6); fill_stroke(cr, H_('#8A5A2E', tod), 4)
        for k in range(4):
            px = 2210+k*130; ell(cr, px, 330, 56, 56); fill_stroke(cr, H_('#F6F1E7', tod), 4); ell(cr, px, 330, 38, 38); stroke(cr, H_('#3E7CB1', tod), 6)
    def main(cr, tod):
        rnd = random.Random(722)
        # table top cloth from the back edge forward; it drops off on the left
        cr.move_to(T_LEFT, T_BACK); cr.line_to(Wd+40, T_BACK); cr.line_to(Wd+40, Hd); cr.line_to(T_LEFT-80, Hd); cr.close_path()
        g = cairo.LinearGradient(0, T_BACK, 0, Hd); g.add_color_stop_rgb(0, *H_('#F2EBDA', tod)[:3]); g.add_color_stop_rgb(1, *H_('#FBF7EE', tod)[:3]); cr.set_source(g); cr.fill()
        cr.move_to(T_LEFT, T_BACK); cr.line_to(Wd+40, T_BACK); stroke(cr, OUT+(1,), 5)
        for k in range(14):   # woven pattern on the cloth
            y = T_BACK+30+k*28
            cr.move_to(T_LEFT-k*6, y); cr.line_to(Wd, y); stroke(cr, H_('#E6DCC4', tod, 0.7), 2)
        cr.rectangle(T_LEFT, 1150, Wd, 24); fill(cr, H_('#3E7CB1', tod, 0.85))
        for k in range(int(Wd/40)): ell(cr, T_LEFT+20+k*40, 1162, 6, 6); fill(cr, H_('#F2EBDA', tod))
        # the drop on the left: dark room below and the hanging cloth edge
        cr.move_to(0, T_BACK); cr.line_to(T_LEFT, T_BACK); cr.line_to(T_LEFT-80, Hd); cr.line_to(0, Hd); cr.close_path(); fill(cr, H_('#4A3424', tod))
        cr.move_to(T_LEFT, T_BACK); cr.curve_to(T_LEFT-20, 1000, T_LEFT-60, 1100, T_LEFT-80, Hd); cr.line_to(T_LEFT-150, Hd); cr.curve_to(T_LEFT-120, 1100, T_LEFT-70, 1000, T_LEFT, T_BACK)
        cr.close_path(); fill_stroke(cr, H_('#E6DCC4', tod), 4)
        # the feast
        cheese_wheel(cr, CHEESE[0], CHEESE[1], 1.0)
        candle(cr, CANDLE[0], CANDLE[1], 0, 1.0, 0)
        grapes(cr, GRAPES[0], GRAPES[1], 1.0)
        for i, (dx, cut) in enumerate(((0, False), (110, True), (60, False))): fig(cr, FIGS[0]+dx, FIGS[1]+10*i-20, 0.9, cut)
        honey_cake(cr, CAKE[0], CAKE[1], 1.0)
        # jug
        jx = 2620
        cr.move_to(jx-90, T_GY); cr.curve_to(jx-140, T_GY-140, jx-60, T_GY-260, jx-60, T_GY-330); cr.line_to(jx+60, T_GY-330); cr.curve_to(jx+60, T_GY-260, jx+140, T_GY-140, jx+90, T_GY); cr.close_path(); fill_stroke(cr, H_('#B5582F', tod), 5)
        for k in range(5): cr.move_to(jx-95+k*48-12, T_GY-150); cr.line_to(jx-95+k*48, T_GY-170); cr.line_to(jx-95+k*48+12, T_GY-150); stroke(cr, H_('#F2EBDA', tod), 4)
    def fg(cr, tod): pass
    return dict(size=(Wd, Hd), layers=dict(back=back, main=main, fg=fg), ref=(1400, 600), gy=GY)

# ---------------- down on the floor ----------------
F7_GY = 1060
HOLE = (1500, F7_GY); HOLE_W, HOLE_H = 120, 230
def hole_path(cr, grow=0):
    x, y = HOLE; w, h = HOLE_W+grow, HOLE_H+grow
    cr.move_to(x-w, y); cr.line_to(x-w, y-h+w); cr.arc(x, y-h+w, w, math.pi, 2*math.pi); cr.line_to(x+w, y); cr.close_path()

def L_floor():
    Wd, Hd = 2800, 1250; GY = F7_GY
    def back(cr, tod):
        rnd = random.Random(731)
        cr.set_source_rgba(*H_('#E9D3A8', tod)); cr.paint(); dabs(cr, rnd, 0, 0, Wd, Hd, H_('#D9BE8E', tod), 300, 20, 60, 0.25)
        for k in range(0, Wd, 120):
            for j in range(0, 900, 140):
                x = k+(60 if (j//140) % 2 else 0); y = j+40
                ell(cr, x, y, 7, 14, 0.5); fill(cr, H_('#B79A6E', tod, 0.6)); ell(cr, x+12, y+4, 7, 14, -0.5); fill(cr, H_('#B79A6E', tod, 0.6))
    def main(cr, tod):
        rnd = random.Random(732)
        # wall close-up (same paper, bigger)
        cr.rectangle(0, 0, Wd, GY); cr.set_source_rgba(*H_('#E4CB9C', tod)); cr.fill()
        dabs(cr, rnd, 0, 0, Wd, GY, H_('#D2B482', tod), 200, 30, 90, 0.25)
        for k in range(0, Wd, 260):
            for j in range(0, 700, 300):
                x = k+(130 if (j//300) % 2 else 0); y = j+120
                ell(cr, x, y, 16, 32, 0.5); fill(cr, H_('#B79A6E', tod, 0.55)); ell(cr, x+26, y+8, 16, 32, -0.5); fill(cr, H_('#B79A6E', tod, 0.55))
        # skirting board
        cr.rectangle(-10, GY-260, Wd+20, 260); fill_stroke(cr, H_('#7A5A3A', tod), 5)
        cr.rectangle(-10, GY-260, Wd+20, 30); fill_stroke(cr, H_('#8E6B48', tod), 4)
        for _ in range(30):
            x = rnd.uniform(0, Wd); cr.move_to(x, GY-220); cr.curve_to(x+60, GY-180, x+20, GY-90, x+90, GY-20); stroke(cr, H_('#6B4E32', tod, 0.6), 3)
        # the mouse hole
        hole_path(cr, 18); fill_stroke(cr, H_('#5E4430', tod), 5)
        hole_path(cr); g = cairo.RadialGradient(HOLE[0], HOLE[1]-60, 10, HOLE[0], HOLE[1]-60, 220); g.add_color_stop_rgb(0, 0.10, 0.07, 0.05); g.add_color_stop_rgb(1, 0.03, 0.02, 0.02); cr.set_source(g); cr.fill()
        # floor tiles
        cr.rectangle(0, GY, Wd, Hd-GY); cr.set_source_rgba(*H_('#C8733F', tod)); cr.fill()
        for row in range(4):
            y = GY+row*50; h = 46+row*8; off = (row % 2)*80
            for x in range(-160+off, Wd+160, 160):
                rrect(cr, x+4, y+3, 152, h-4, 6); cr.set_source_rgba(*H_('#D98A52', tod, 0.8)); cr.fill_preserve(); cr.set_source_rgba(*H_('#9E4A2A', tod, 1)); cr.set_line_width(3); cr.stroke()
        cr.move_to(0, GY); cr.line_to(Wd, GY); stroke(cr, OUT+(1,), 5)
        # giant table leg on the left, cloth hem above
        lx = 420
        cr.move_to(lx-90, GY+30); cr.line_to(lx-70, GY-120); cr.curve_to(lx-150, GY-220, lx-150, GY-330, lx-70, GY-420); cr.line_to(lx-60, -40); cr.line_to(lx+60, -40); cr.line_to(lx+70, GY-420)
        cr.curve_to(lx+150, GY-330, lx+150, GY-220, lx+70, GY-120); cr.line_to(lx+90, GY+30); cr.close_path(); fill_stroke(cr, H_('#8A5A2E', tod), 5)
        for y in (GY-420, GY-120, 200): cr.move_to(lx-70, y); cr.line_to(lx+70, y); stroke(cr, H_('#6B4422', tod), 4)
        cr.move_to(lx-30, -40); cr.line_to(lx-28, GY-430); stroke(cr, H_('#A8754A', tod, 0.7), 10)
        cr.move_to(-20, -40); cr.line_to(900, -40); cr.line_to(900, 150); cr.curve_to(700, 175, 300, 160, -20, 180); cr.close_path(); fill_stroke(cr, H_('#F2EBDA', tod), 5)
        cr.rectangle(-20, 120, 920, 22); fill(cr, H_('#3E7CB1', tod, 0.85))
        # chair leg on the right and a rug edge
        cx = 2450
        cr.move_to(cx-40, GY+20); cr.line_to(cx-50, -40); cr.line_to(cx+50, -40); cr.line_to(cx+40, GY+20); cr.close_path(); fill_stroke(cr, H_('#7A4A2A', tod), 5)
        for y in (GY-300, 300): rrect(cr, cx-60, y, 120, 40, 12); fill_stroke(cr, H_('#8A5A2E', tod), 4)
        cr.move_to(1900, Hd); cr.line_to(2050, GY+110); cr.line_to(Wd+40, GY+110); cr.line_to(Wd+40, Hd); cr.close_path(); fill_stroke(cr, H_('#B8432F', tod), 5)
        cr.move_to(1980, Hd-30); cr.line_to(2090, GY+140); cr.line_to(Wd+40, GY+140); stroke(cr, H_('#E8B53C', tod), 8)
    def fg(cr, tod): pass
    return dict(size=(Wd, Hd), layers=dict(back=back, main=main, fg=fg), ref=(1400, 600), gy=GY)

from chars7 import cheese_wheel, candle, grapes, fig, honey_cake
bgs.LOCS['roots'] = L_roots; bgs.LOCS['street'] = L_street; bgs.LOCS['table'] = L_table; bgs.LOCS['floor'] = L_floor
