"""Episode 4 locations (bug's-eye view of the meadow):
   'field' (summer), 'field_autumn', 'field_winter' — giant grass, poppies, wheat, Tzitzi's stone, the anthill door.
   'nest' — inside the ants' home. Also adds a 'winter' time of day."""
import bgs, engine
from bgs import *

bgs.SKY['winter'] = ['#8E9DB4', '#C5CFDC', '#E9ECEF']
bgs.TINT['winter'] = (0.9, 0.94, 1.04)
engine.GRADE['winter'] = (0.75, 0.85, 1.0, 0.08)

F_GY = 1000
STONE = (900, F_GY)        # Tzitzi's flat stone (top at F_GY-70)
STONE_TOP = F_GY-72
HILL = (2950, F_GY)        # anthill centre; door at DOOR
DOOR = (2950, F_GY-62)
DOOR_R = 66


def _blade(cr, x, base, h, bend, w, col):
    cr.move_to(x-w/2, base); cr.curve_to(x-w/2, base-h*0.5, x+bend*0.6-w*0.2, base-h*0.85, x+bend, base-h)
    cr.curve_to(x+bend*0.6+w*0.2, base-h*0.85, x+w/2, base-h*0.5, x+w/2, base); cr.close_path(); fill(cr, col)


def _poppy(cr, x, base, h, tod, rnd, season):
    stem = H_('#5E7A3A', tod) if season != 'winter' else H_('#8A7A5A', tod)
    lean = rnd.uniform(-40, 40)
    cr.move_to(x, base); cr.curve_to(x, base-h*0.5, x+lean, base-h*0.8, x+lean, base-h); stroke(cr, OUT+(1,), 13)
    cr.move_to(x, base); cr.curve_to(x, base-h*0.5, x+lean, base-h*0.8, x+lean, base-h); stroke(cr, stem, 8)
    hx, hy = x+lean, base-h
    if season == 'summer':
        for k in range(5):
            a = k*2*math.pi/5+rnd.uniform(-0.2, 0.2)
            ell(cr, hx+math.cos(a)*42, hy+math.sin(a)*30-10, 50, 38, a); fill_stroke(cr, H_('#D93A2B', tod), 4)
        ell(cr, hx, hy-12, 22, 18); fill_stroke(cr, H_('#3B2A20', tod), 3)
        for k in range(8):
            a = k*math.pi/4; cr.move_to(hx, hy-12); cr.line_to(hx+math.cos(a)*30, hy-12+math.sin(a)*24)
        stroke(cr, H_('#2B211B', tod, 0.8), 2.5)
    else:   # dry seed head
        ell(cr, hx, hy, 24, 28); fill_stroke(cr, H_('#9C8A5A', tod), 4)
        rrect(cr, hx-26, hy-32, 52, 10, 4); fill_stroke(cr, H_('#7A6A44', tod), 3)
        if season == 'winter': ell(cr, hx, hy-34, 30, 10); fill(cr, (1, 1, 1, 0.95))


def _daisy(cr, x, base, h, tod, rnd):
    cr.move_to(x, base); cr.line_to(x+rnd.uniform(-20, 20), base-h); stroke(cr, OUT+(1,), 10); cr.move_to(x, base); cr.line_to(x, base-h)
    stroke(cr, H_('#6E8B3D', tod), 6)
    for k in range(12):
        a = k*math.pi/6; ell(cr, x+math.cos(a)*30, base-h+math.sin(a)*30, 22, 9, a); fill_stroke(cr, H_('#F6F1E7', tod), 2.5)
    ell(cr, x, base-h, 17, 17); fill_stroke(cr, H_('#E8B53C', tod), 3)


def _wheat(cr, x, base, h, tod, rnd, season):
    col = H_('#D9B86A', tod) if season == 'summer' else H_('#B59A5A', tod)
    bend = rnd.uniform(30, 90)
    cr.move_to(x, base); cr.curve_to(x, base-h*0.6, x+bend*0.5, base-h*0.9, x+bend, base-h); stroke(cr, OUT+(1,), 9)
    cr.move_to(x, base); cr.curve_to(x, base-h*0.6, x+bend*0.5, base-h*0.9, x+bend, base-h); stroke(cr, col, 5)
    if season == 'winter': return
    for k in range(7):
        yy = base-h-k*24; xx = x+bend+k*5
        for sd in (-1, 1):
            ell(cr, xx+sd*14, yy, 13, 20, sd*0.5); fill_stroke(cr, H_('#E2B65A', tod), 2.5)
    ell(cr, x+bend+36, base-h-176, 10, 14); fill_stroke(cr, H_('#E2B65A', tod), 2.5)


def _stone(cr, tod, snow):
    x, y = STONE
    cr.move_to(x-170, y+10); cr.curve_to(x-180, y-50, x-110, y-78, x-10, y-74); cr.curve_to(x+110, y-80, x+180, y-50, x+170, y+10); cr.close_path()
    fill_stroke(cr, H_('#B8AE9C', tod), 5)
    ell(cr, x-60, y-52, 60, 12, -0.05); fill(cr, H_('#D6CDBA', tod, 0.8))
    for k in range(5): ell(cr, x-120+k*60, y-20+(k % 2)*12, 9, 6); fill(cr, H_('#8E8574', tod, 0.6))
    if snow:
        cr.move_to(x-168, y-40); cr.curve_to(x-150, y-92, x+140, y-96, x+168, y-40); cr.curve_to(x+120, y-58, x+60, y-48, x, y-60)
        cr.curve_to(x-60, y-46, x-120, y-60, x-168, y-40); cr.close_path(); fill_stroke(cr, (0.97, 0.98, 1, 1), 3)


def _anthill(cr, tod, season, rnd):
    x, y = HILL
    soil = H_('#A0784E', tod); dk = H_('#7A5A3A', tod)
    cr.move_to(x-420, y+20); cr.curve_to(x-330, y-180, x-160, y-330, x, y-330); cr.curve_to(x+160, y-330, x+330, y-180, x+420, y+20); cr.close_path()
    fill_stroke(cr, soil, 5)
    for _ in range(260):
        ell(cr, x+rnd.uniform(-360, 360), y-rnd.uniform(0, 300), rnd.uniform(3, 8), rnd.uniform(2, 5)); fill(cr, H_('#8A6440', tod, 0.55))
    cr.save(); cr.move_to(x-420, y+20); cr.curve_to(x-330, y-180, x-160, y-330, x, y-330); cr.curve_to(x+160, y-330, x+330, y-180, x+420, y+20)
    cr.close_path(); cr.clip()
    if season == 'winter':
        cr.move_to(x-420, y-120); cr.curve_to(x-260, y-260, x-140, y-380, x, y-380); cr.curve_to(x+140, y-380, x+260, y-260, x+420, y-120)
        cr.curve_to(x+300, y-180, x+200, y-200, x+100, y-230); cr.curve_to(x, y-210, x-100, y-240, x-200, y-200); cr.curve_to(x-300, y-170, x-380, y-140, x-420, y-120)
        fill(cr, (0.97, 0.98, 1, 1))
    cr.restore()
    # chimney hole + little top sprout
    ell(cr, x+40, y-318, 30, 10); fill(cr, H_('#4A3424', tod))
    # door frame + round door
    dx, dy = DOOR
    ell(cr, dx, dy, DOOR_R+18, DOOR_R+14); fill_stroke(cr, dk, 4)
    for k in range(10):
        a = math.pi+k*math.pi/9; ell(cr, dx+math.cos(a)*(DOOR_R+12), dy+math.sin(a)*(DOOR_R+10), 12, 9, a); fill_stroke(cr, H_('#B8AE9C', tod), 2.5)
    # step
    rrect(cr, dx-90, y-8, 180, 22, 8); fill_stroke(cr, H_('#B8AE9C', tod), 3)
    if season == 'winter':
        ell(cr, x-260, y-30, 140, 28); fill(cr, (0.97, 0.98, 1, 1)); ell(cr, x+280, y-26, 140, 26); fill(cr, (0.97, 0.98, 1, 1))
    # sign
    sx, sy = x+230, y-90
    cr.move_to(sx, y); cr.line_to(sx, sy); stroke(cr, OUT+(1,), 10); cr.move_to(sx, y); cr.line_to(sx, sy); stroke(cr, dk, 6)
    rrect(cr, sx-55, sy-60, 110, 50, 8); fill_stroke(cr, H_('#C99A52', tod), 3)
    cr.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(24)
    e = cr.text_extents("Ants"); cr.move_to(sx-e.x_advance/2, sy-26); cr.set_source_rgba(*H_('#4A3424', tod)); cr.show_text("Ants")
    if season == 'winter': rrect(cr, sx-58, sy-68, 116, 14, 7); fill(cr, (0.97, 0.98, 1, 1))


def door(cr, open_k, tod, warm=1.0):
    """The round door itself (drawn per-frame so it can open). open_k 0..1 swings it aside, showing warm light."""
    dx, dy = DOOR; r = DOOR_R
    ell(cr, dx, dy, r, r-4); fill(cr, (0.12, 0.07, 0.04, 1))
    if open_k > 0:
        glow(cr, dx, dy, r*2.4, (1, 0.7, 0.3), 0.55*open_k*warm)
        ell(cr, dx, dy, r, r-4); fill(cr, (1, 0.72, 0.35, 0.8*open_k*warm))
    w = r*(1-0.85*open_k)
    cx = dx-r+w
    ell(cr, cx, dy, w, r-4); fill_stroke(cr, H_('#8A5A2E', tod), 4)
    if w > 12:
        cr.save(); ell(cr, cx, dy, w, r-4); cr.clip()
        for k in range(-3, 4): cr.move_to(cx+k*w*0.3, dy-r); cr.line_to(cx+k*w*0.3, dy+r)
        stroke(cr, H_('#6B4422', tod, 0.7), 3); cr.restore()
        ell(cr, cx, dy-18, w*0.32, 14); fill_stroke(cr, (1, 0.8, 0.45, 1) if warm else H_('#4A3424', tod), 3)
        ell(cr, cx+w*0.6, dy+8, 6, 6); fill_stroke(cr, H_('#C9963B', tod), 2)


def _field(season):
    def L():
        Wd, Hd = 3600, 1300; GY = F_GY
        def back(cr, tod):
            sky(cr, Wd, Hd, tod, horizon=760)
            rnd = random.Random(401)
            hills(cr, Wd, 640, 160, H_('#93A4AC' if season != 'winter' else '#A9B3C2', tod), 7, 90)
            if season == 'winter':
                hills(cr, Wd, 560, 60, (0.95, 0.96, 0.98, 0.85), 7, 90)
            hills(cr, Wd, 720, 120, H_({'summer': '#8FA066', 'autumn': '#A89A5E', 'winter': '#B7BDB4'}[season], tod), 19, 70)
            for i in range(10):
                x = 200+i*340+rnd.uniform(-60, 60); y = 690+rnd.uniform(-20, 20)
                cr.rectangle(x, y-24, 38, 24); fill(cr, H_('#EDE5D5', tod))
                cr.move_to(x-4, y-24); cr.line_to(x+19, y-36); cr.line_to(x+42, y-24); fill(cr, H_('#C8643B', tod))
            for i in range(26):
                olive_tree_small(cr, rnd.uniform(0, Wd), 740+rnd.uniform(0, 50), 0.5, tod, rnd)
            # distant giant grass silhouettes (soft)
            gcol = {'summer': '#9DB07A', 'autumn': '#C2A868', 'winter': '#C9C6B6'}[season]
            for _ in range(70):
                x = rnd.uniform(0, Wd); _blade(cr, x, 900, rnd.uniform(250, 480), rnd.uniform(-60, 60), rnd.uniform(14, 26), H_(gcol, tod, 0.55))
        def main(cr, tod):
            rnd = random.Random(402)
            gc = {'summer': ['#B9A85E', '#8E7A44'], 'autumn': ['#B89A5A', '#8A6A3E'], 'winter': ['#C8C4B8', '#9A9288']}[season]
            ground(cr, Wd, 880, Hd, gc, tod, 403, 900)
            # big stalks behind the action line
            bl = {'summer': ['#6E8B3D', '#86A04A', '#5E7A3A'], 'autumn': ['#A8904A', '#B89A52', '#8E7A3E'], 'winter': ['#9A9070', '#A8A088', '#8A8068']}[season]
            for _ in range(90):
                x = rnd.uniform(0, Wd)
                if 2500 < x < 3400: continue
                _blade(cr, x, 905, rnd.uniform(260, 620), rnd.uniform(-90, 90), rnd.uniform(16, 30), H_(rnd.choice(bl), tod, 0.95))
            for x in (300, 1500, 1900, 2350, 3500):
                _wheat(cr, x+rnd.uniform(-40, 40), 905, rnd.uniform(520, 680), tod, rnd, season)
            for x in (120, 600, 1250, 1700, 2150, 3380):
                _poppy(cr, x+rnd.uniform(-40, 40), 905, rnd.uniform(380, 560), tod, rnd, season)
            if season == 'summer':
                for x in (450, 1380, 2050): _daisy(cr, x, 905, rnd.uniform(240, 330), tod, rnd)
            # packed-earth ant trail
            cr.move_to(0, GY-14); cr.curve_to(1200, GY-20, 2400, GY-10, Wd, GY-16); cr.line_to(Wd, GY+40); cr.curve_to(2400, GY+48, 1200, GY+36, 0, GY+44); cr.close_path()
            fill(cr, H_('#C9A56E' if season != 'winter' else '#D8D4CC', tod, 0.9))
            if season == 'autumn':
                for _ in range(60):
                    x, y = rnd.uniform(0, Wd), rnd.uniform(900, Hd)
                    cr.save(); cr.translate(x, y); cr.rotate(rnd.uniform(0, 3)); ell(cr, 0, 0, 22, 9); cr.restore()
                    fill_stroke(cr, H_(rnd.choice(['#D98A3A', '#C9643B', '#E8B53C']), tod), 2.5)
            if season == 'winter':
                g = cairo.LinearGradient(0, 880, 0, Hd); g.add_color_stop_rgba(0, 0.96, 0.97, 1, 0.75); g.add_color_stop_rgba(1, 0.92, 0.94, 0.98, 0.95)
                cr.move_to(0, 900);
                for x in range(0, Wd+100, 100): cr.line_to(x, 895+12*math.sin(x/170))
                cr.line_to(Wd, Hd); cr.line_to(0, Hd); cr.close_path(); cr.set_source(g); cr.fill()
                for _ in range(400):
                    ell(cr, rnd.uniform(0, Wd), rnd.uniform(900, Hd), rnd.uniform(6, 20), rnd.uniform(2, 6)); fill(cr, (0.82, 0.86, 0.94, 0.35))
            _stone(cr, tod, season == 'winter')
            _anthill(cr, tod, season, rnd)
        def fg(cr, tod):
            rnd = random.Random(404)
            col = {'summer': '#5E7A3A', 'autumn': '#8E7A3E', 'winter': '#8A8068'}[season]
            for x in range(-40, Wd+200, 130):
                for k in range(4):
                    _blade(cr, x+k*14+rnd.uniform(-10, 10), Hd+10, rnd.uniform(120, 190), rnd.uniform(-40, 40), 16, H_(col, tod))
                if season == 'winter':
                    ell(cr, x+30, Hd-10, 90, 30); fill(cr, (0.96, 0.97, 1, 1))
        return dict(size=(Wd, Hd), layers=dict(back=back, main=main, fg=fg), ref=(1800, 700), gy=GY)
    return L


NEST_GY = 980
NEST_DOOR = (330, NEST_GY-150)
STOVE = (1900, NEST_GY)
def L_nest():
    Wd, Hd = 2600, 1200; GY = NEST_GY
    def back(cr, tod):
        g = cairo.LinearGradient(0, 0, 0, Hd); g.add_color_stop_rgb(0, *H_('#5A3E28', tod)[:3]); g.add_color_stop_rgb(1, *H_('#3E2A1A', tod)[:3])
        cr.set_source(g); cr.paint()
        rnd = random.Random(501)
        dabs(cr, rnd, 0, 0, Wd, Hd, H_('#6E4E34', tod), 700, 10, 40, 0.18)
    def main(cr, tod):
        rnd = random.Random(502)
        wall = H_('#9A7450', tod); wall2 = H_('#86623F', tod)
        # chamber wall: big rounded room carved in earth
        cr.move_to(-50, Hd); cr.line_to(-50, 260); cr.curve_to(300, 60, 900, 20, 1300, 20); cr.curve_to(1800, 20, 2300, 60, 2650, 260); cr.line_to(2650, Hd); cr.close_path()
        fill(cr, wall)
        for _ in range(900):
            ell(cr, rnd.uniform(0, Wd), rnd.uniform(40, GY), rnd.uniform(3, 9), rnd.uniform(2, 6)); fill(cr, H_('#7A5A3A', tod, 0.45))
        # tunnels (dark arches)
        for tx, ty, tw, th in ((1150, GY, 170, 300), (2380, GY, 150, 260)):
            cr.move_to(tx-tw, ty); cr.line_to(tx-tw, ty-th+tw); cr.arc(tx, ty-th+tw, tw, math.pi, 0); cr.line_to(tx+tw, ty); cr.close_path()
            fill_stroke(cr, H_('#2E1E12', tod), 6)
        # storage alcoves full of food
        for ax, ay, kind in ((700, 520, 'grain'), (1600, 470, 'seed'), (2150, 560, 'olive')):
            ell(cr, ax, ay, 200, 120); fill_stroke(cr, H_('#5A3E28', tod), 6)
            cr.save(); ell(cr, ax, ay, 200, 120); cr.clip()
            for row in range(5):
                for k in range(9-row):
                    px = ax-150+row*18+k*38+rnd.uniform(-4, 4); py = ay+95-row*30
                    if kind == 'grain':
                        cr.save(); cr.translate(px, py); cr.rotate(rnd.uniform(-0.5, 0.5)); ell(cr, 0, 0, 14, 22); cr.restore(); fill_stroke(cr, H_('#E2B65A', tod), 2.5)
                    elif kind == 'seed':
                        ell(cr, px, py, 18, 13, rnd.uniform(0, 3)); fill_stroke(cr, H_(rnd.choice(['#8A5A2E', '#6B4422', '#A8743A']), tod), 2.5)
                    else:
                        ell(cr, px, py, 16, 20, 0.4); fill_stroke(cr, H_('#3F3A5A', tod), 2.5)
            cr.restore()
            ell(cr, ax, ay, 200, 120); stroke(cr, OUT+(1,), 5)
        # floor
        cr.rectangle(0, GY-10, Wd, Hd-GY+10); fill(cr, H_('#B08A62', tod))
        cr.move_to(0, GY-10); cr.line_to(Wd, GY-10); stroke(cr, OUT+(1,), 5)
        for _ in range(250):
            ell(cr, rnd.uniform(0, Wd), rnd.uniform(GY, Hd), rnd.uniform(4, 12), rnd.uniform(2, 4)); fill(cr, H_('#9A7450', tod, 0.6))
        # rug
        ell(cr, 1300, GY+80, 520, 70); fill_stroke(cr, H_('#B8432F', tod), 5)
        ell(cr, 1300, GY+80, 440, 52); stroke(cr, H_('#E8B53C', tod), 6)
        ell(cr, 1300, GY+80, 340, 38); stroke(cr, H_('#3E7CB1', tod), 6)
        # entrance passage with steps going up to the round door (left)
        dx, dy = NEST_DOOR
        for k in range(5):
            rrect(cr, dx-150+k*44, GY-10-k*30, 300-k*44, 32, 6); fill_stroke(cr, H_('#B8AE9C', tod), 3)
        ell(cr, dx, dy-40, 100, 100); fill_stroke(cr, H_('#5A3E28', tod), 6)
        ell(cr, dx, dy-40, 82, 82); fill_stroke(cr, H_('#8A5A2E', tod), 4)
        cr.save(); ell(cr, dx, dy-40, 82, 82); cr.clip()
        for k in range(-3, 4): cr.move_to(dx+k*26, dy-140); cr.line_to(dx+k*26, dy+60)
        stroke(cr, H_('#6B4422', tod, 0.7), 3); cr.restore()
        ell(cr, dx+50, dy-30, 7, 7); fill_stroke(cr, H_('#C9963B', tod), 2)
        # stove (clay oven) on the right
        sx, sy = STOVE
        cr.move_to(sx-130, sy); cr.curve_to(sx-130, sy-200, sx+130, sy-200, sx+130, sy); cr.close_path(); fill_stroke(cr, H_('#C8643B', tod), 5)
        rrect(cr, sx-20, sy-300, 40, 140, 6); fill_stroke(cr, H_('#B5582F', tod), 4)
        cr.move_to(sx-60, sy); cr.curve_to(sx-60, sy-90, sx+60, sy-90, sx+60, sy); cr.close_path(); fill(cr, H_('#2E1E12', tod))
        # table + stools
        tx = 860
        rrect(cr, tx-150, GY-150, 300, 26, 10); fill_stroke(cr, H_('#B5793F', tod), 4)
        for k in (-110, 110): rrect(cr, tx+k-10, GY-126, 20, 120, 5); fill_stroke(cr, H_('#8A5A2E', tod), 3)
        for k in (-240, 240): rrect(cr, tx+k-40, GY-70, 80, 18, 7); fill_stroke(cr, H_('#B5793F', tod), 3); rrect(cr, tx+k-8, GY-52, 16, 52, 4); fill_stroke(cr, H_('#8A5A2E', tod), 3)
        for k, (px, kind) in enumerate(((tx-80, 0), (tx, 1), (tx+80, 2))):
            ell(cr, px, GY-160, 40, 10); fill_stroke(cr, H_('#EDE5D5', tod), 3)
            if kind == 0: ell(cr, px, GY-176, 14, 20); fill_stroke(cr, H_('#E2B65A', tod), 2.5)
            elif kind == 1: ell(cr, px, GY-172, 18, 14); fill_stroke(cr, H_('#8A5A2E', tod), 2.5)
            else: ell(cr, px, GY-176, 15, 19, 0.4); fill_stroke(cr, H_('#3F3A5A', tod), 2.5)
        # roots hanging from the ceiling
        for x in (500, 1050, 1450, 1850, 2250):
            L_ = rnd.uniform(80, 170)
            cr.move_to(x, 40); cr.curve_to(x+20, 40+L_*0.4, x-20, 40+L_*0.7, x+6, 40+L_); stroke(cr, H_('#5A3E28', tod), 7)
    def fg(cr, tod):
        rnd = random.Random(503)
        cr.move_to(-50, Hd); cr.line_to(-50, -50); cr.line_to(140, -50); cr.curve_to(60, 300, 80, 800, 40, Hd); cr.close_path(); fill(cr, H_('#3E2A1A', tod))
        cr.move_to(Wd+50, Hd); cr.line_to(Wd+50, -50); cr.line_to(Wd-140, -50); cr.curve_to(Wd-60, 300, Wd-80, 800, Wd-40, Hd); cr.close_path(); fill(cr, H_('#3E2A1A', tod))
    return dict(size=(Wd, Hd), layers=dict(back=back, main=main, fg=fg), ref=(1300, 600), gy=GY)

NEST_LAMPS = [(520, 300), (1300, 160), (2000, 330), (2500, 420)]
def nest_lamps(cr, t):
    for i, (x, y) in enumerate(NEST_LAMPS):
        f = 0.88+0.12*math.sin(t*5+i*2)
        glow(cr, x, y+30, 260, (1, 0.7, 0.3), 0.35*f)
        cr.move_to(x, y-60); cr.line_to(x, y); stroke(cr, OUT+(1,), 2.5)
        ell(cr, x, y+26, 22, 28); fill_stroke(cr, (1, 0.75*f, 0.38, 1), 3)
def stove_fire(cr, t):
    sx, sy = STOVE
    glow(cr, sx, sy-40, 320, (1, 0.6, 0.25), 0.45)
    for k in range(3):
        fl = 1+0.15*math.sin(t*9+k*2)
        cr.save(); cr.translate(sx-28+k*28, sy-6); cr.scale(fl, fl*(1+0.1*math.sin(t*7+k)))
        cr.move_to(0, 0); cr.curve_to(16, -10, 8, -36, 0, -54); cr.curve_to(-8, -36, -16, -10, 0, 0); fill(cr, (1, 0.55, 0.15, 0.95))
        cr.move_to(0, -2); cr.curve_to(8, -8, 4, -22, 0, -32); cr.curve_to(-4, -22, -8, -8, 0, -2); fill(cr, (1, 0.92, 0.5, 1))
        cr.restore()

bgs.LOCS['field'] = _field('summer')
bgs.LOCS['field_autumn'] = _field('autumn')
bgs.LOCS['field_winter'] = _field('winter')
bgs.LOCS['nest'] = L_nest
