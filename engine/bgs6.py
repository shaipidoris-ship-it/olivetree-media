"""Episode 6 locations: 'den' (Alepou's garden) and 'terrace' (Lela's roof terrace above the sea, nest on the chimney)."""
import bgs, bgs2
from bgs import *
DEN_GY = 960; DEN_T = 1250        # ground line, table x
TER_GY = 960; TER_T = 1350

def lights(cr, t, pts, k=1.0):
    for i, (x, y) in enumerate(pts):
        f = 0.85+0.15*math.sin(t*4+i*2); glow(cr, x, y, 70, (1, 0.75, 0.35), 0.45*f*k)
        ell(cr, x, y, 11, 14); fill_stroke(cr, (1, 0.80*f, 0.42, 1), 2.5)
def garland(x0, y0, x1, y1, n, sag):
    return [(lerp(x0, x1, i/(n-1)), lerp(y0, y1, i/(n-1))+sag*math.sin(math.pi*i/(n-1))) for i in range(n)]
def wire(cr, x0, y0, x1, y1, sag):
    cr.move_to(x0, y0); cr.curve_to(lerp(x0, x1, 0.3), y0+sag*1.25, lerp(x0, x1, 0.7), y1+sag*1.25, x1, y1); stroke(cr, OUT+(1,), 3)
DEN_G = (820, 470, 1800, 440, 10, 90)
TER_G = (860, 420, 1900, 400, 10, 100)

def pot(cr, x, y, s, tod, rnd, flower='#D9462F'):
    foliage_blob(cr, rnd, x, y-74*s, 40*s, [H_('#3E5E33', tod), H_('#58773F', tod), H_('#7FA055', tod)], 14)
    for _ in range(12): ell(cr, x+rnd.uniform(-38, 38)*s, y-74*s+rnd.uniform(-26, 18)*s, 7*s, 6*s); fill(cr, H_(flower, tod))
    cr.move_to(x-30*s, y-52*s); cr.line_to(x-22*s, y); cr.line_to(x+22*s, y); cr.line_to(x+30*s, y-52*s); cr.close_path(); fill_stroke(cr, H_('#B5582F', tod), 3.5)
    rrect(cr, x-34*s, y-60*s, 68*s, 14*s, 4); fill_stroke(cr, H_('#C8733F', tod), 3.5)

def L_den():
    Wd, Hd = 2600, 1250; GY = DEN_GY
    def back(cr, tod):
        sky(cr, Wd, Hd, tod, horizon=700); rnd = random.Random(601)
        hills(cr, Wd, 640, 160, H_('#8FA0A8', tod), 5, 90)
        cr.rectangle(0, 650, Wd, 26); fill(cr, H_('#3E7CB1', tod, 0.85))
        hills(cr, Wd, 730, 120, H_('#7E9466', tod), 17, 70)
        for i in range(26): olive_tree_small(cr, rnd.uniform(0, Wd), 770+rnd.uniform(0, 40), 0.6, tod, rnd)
    def main(cr, tod):
        rnd = random.Random(602)
        # the fox's hill with a round door
        ground(cr, Wd, 780, Hd, ['#B9AE68', '#857A44'], tod, 603, 900)
        cr.move_to(1560, 800); cr.curve_to(1640, 560, 1860, 380, 2120, 400); cr.curve_to(2380, 420, 2520, 600, 2600, 700); cr.line_to(2600, 860); cr.curve_to(2200, 900, 1800, 870, 1560, 800); cr.close_path()
        fill_stroke(cr, H_('#7F9455', tod), 5)
        cr.save(); cr.move_to(1560, 800); cr.curve_to(1640, 560, 1860, 380, 2120, 400); cr.curve_to(2380, 420, 2520, 600, 2600, 700); cr.line_to(2600, 860); cr.curve_to(2200, 900, 1800, 870, 1560, 800); cr.clip()
        dabs(cr, rnd, 1560, 400, 2600, 880, H_('#A3AE6A', tod), 300, 8, 30, 0.22); cr.restore()
        dx, dy = 1990, 742
        for k in range(13):
            a = math.pi+math.pi*k/12; ell(cr, dx+math.cos(a)*118, dy+math.sin(a)*130, 24, 20, a); fill_stroke(cr, H_('#B8A48A', tod), 3.5)
        cr.new_path(); cr.move_to(dx-98, dy+112); cr.line_to(dx-98, dy); cr.save(); cr.translate(dx, dy); cr.scale(98, 110); cr.arc(0, 0, 1, math.pi, 2*math.pi); cr.restore(); cr.line_to(dx+98, dy+112); cr.close_path(); fill_stroke(cr, H_('#B8432F', tod), 5)
        for k in (-50, 0, 50): cr.move_to(dx+k, dy-90); cr.line_to(dx+k, dy+110); stroke(cr, H_('#8A3222', tod), 3)
        ell(cr, dx, dy-28, 26, 26); fill_stroke(cr, (1, 0.83, 0.45, 1), 4); cr.move_to(dx-26, dy-28); cr.line_to(dx+26, dy-28); cr.move_to(dx, dy-54); cr.line_to(dx, dy-2); stroke(cr, OUT+(1,), 3)
        ell(cr, dx+62, dy+30, 8, 8); fill_stroke(cr, H_('#C9963B', tod), 3)
        rrect(cr, 2210, 330, 54, 130, 8); fill_stroke(cr, H_('#B8A48A', tod), 4); rrect(cr, 2200, 318, 74, 20, 6); fill_stroke(cr, H_('#8E7A64', tod), 4)
        # path of flat stones from the door
        for k in range(8):
            ell(cr, 1985-k*40, 890+k*20+rnd.uniform(-4, 4), 34, 11); fill_stroke(cr, H_('#CFC0A4', tod), 3)
        bgs2._olive_tree(cr, 620, 900, 0.95, tod, rnd, branch=1)
        for x, h in ((170, 520), (300, 430), (2470, 380)): cypress(cr, x, 850, h, tod, rnd)
        for _ in range(260):
            x, y = rnd.uniform(0, Wd), rnd.uniform(890, Hd); cr.move_to(x, y); cr.line_to(x+rnd.uniform(-6, 6), y-rnd.uniform(10, 24)); stroke(cr, H_('#7E8C4A', tod, 0.7), 2.5)
        pot(cr, 1830, 890, 0.9, tod, rnd); pot(cr, 2170, 890, 0.9, tod, rnd, '#E8B53C')
        # the cooking pot on its little stone hearth
        hx, hy = 1650, 905
        for k in (-60, -20, 20, 60): ell(cr, hx+k, hy, 26, 16); fill_stroke(cr, H_('#A89A88', tod), 3.5)
        glow(cr, hx, hy-14, 70, (1, 0.55, 0.15), 0.6)
        for k in (-26, 0, 24):
            cr.move_to(hx+k-12, hy-6); cr.curve_to(hx+k-14, hy-26, hx+k, hy-30, hx+k, hy-46); cr.curve_to(hx+k+6, hy-30, hx+k+14, hy-26, hx+k+12, hy-6); cr.close_path(); fill(cr, (1, 0.6, 0.2, 0.95))
        cr.move_to(hx-62, hy-108); cr.curve_to(hx-84, hy-60, hx-54, hy-30, hx, hy-30); cr.curve_to(hx+54, hy-30, hx+84, hy-60, hx+62, hy-108); cr.close_path(); fill_stroke(cr, H_('#8A4A2E', tod), 4.5)
        ell(cr, hx, hy-108, 62, 13); fill_stroke(cr, H_('#B5693F', tod), 4); ell(cr, hx, hy-107, 52, 9); fill(cr, H_('#E8B04A', tod))
        cr.move_to(hx+20, hy-108); cr.line_to(hx+62, hy-176); stroke(cr, OUT+(1,), 13); cr.move_to(hx+20, hy-108); cr.line_to(hx+62, hy-176); stroke(cr, H_('#C99A52', tod), 7)
        x0, y0, x1, y1, n, sag = DEN_G; rrect(cr, x1-9, y1-10, 18, GY-y1-60, 6); fill_stroke(cr, H_('#7A5A3A', tod), 4); wire(cr, x0, y0, x1, y1, sag)
    def fg(cr, tod):
        rnd = random.Random(604)
        for x in range(-40, Wd+200, 130):
            for k in range(5):
                cr.move_to(x+k*8, Hd); cr.curve_to(x+k*8, Hd-40, x+k*8+rnd.uniform(-20, 20), Hd-70, x+k*8+rnd.uniform(-30, 30), Hd-rnd.uniform(70, 120)); stroke(cr, H_('#6E7A3A', tod), 5)
    return dict(size=(Wd, Hd), layers=dict(back=back, main=main, fg=fg), ref=(1300, 650), gy=GY)

def L_terrace():
    Wd, Hd = 2600, 1250; GY = TER_GY
    def back(cr, tod):
        sky(cr, Wd, Hd, tod, horizon=640); rnd = random.Random(611)
        cr.rectangle(0, 560, Wd, 700); fill(cr, H_('#3E7CB1', tod))
        for _ in range(150):
            x, y = rnd.uniform(0, Wd), rnd.uniform(570, 860); cr.move_to(x, y); cr.line_to(x+rnd.uniform(20, 60), y); stroke(cr, (1, 0.95, 0.85, 0.22), 3)
        for x, w, h in ((900, 360, 70), (1700, 520, 100), (2300, 260, 60)):
            cr.move_to(x-w/2, 562); cr.curve_to(x-w/4, 562-h, x-w/8, 562-h*1.2, x, 562-h); cr.curve_to(x+w/6, 562-h*0.5, x+w/4, 562-h*0.8, x+w/2, 562); cr.close_path(); fill(cr, H_('#8FA0B8', tod))
        for x, y in ((1400, 600), (1980, 690)):   # little sailing boats
            cr.move_to(x-26, y); cr.line_to(x+26, y); cr.line_to(x+16, y+14); cr.line_to(x-16, y+14); cr.close_path(); fill(cr, H_('#F3EDE1', tod))
            cr.move_to(x, y-4); cr.line_to(x, y-58); cr.line_to(x+26, y-8); cr.close_path(); fill(cr, H_('#F6F1E7', tod))
        for i in range(15): # village roofs below
            x = i*185+rnd.uniform(-20, 20); house(cr, x, 900+rnd.uniform(-20, 30), 150, 100, tod, rnd)
    def main(cr, tod):
        rnd = random.Random(612)
        # parapet wall
        cr.rectangle(0, 790, Wd, 110); fill_stroke(cr, H_('#F3EDE1', tod), 4); rrect(cr, -20, 772, Wd+40, 26, 8); fill_stroke(cr, H_('#FBF7EE', tod), 4)
        dabs(cr, rnd, 0, 800, Wd, 895, H_('#DDD2BC', tod), 130, 10, 40, 0.25)
        # flagstone floor
        g = cairo.LinearGradient(0, 895, 0, Hd); g.add_color_stop_rgb(0, *H_('#DCCBAA', tod)[:3]); g.add_color_stop_rgb(1, *H_('#B59E78', tod)[:3]); cr.set_source(g); cr.rectangle(0, 896, Wd, Hd); cr.fill()
        y = 896; row = 0
        while y < Hd:
            h = 34+row*12; x = -rnd.uniform(0, 100)
            while x < Wd:
                w = rnd.uniform(120, 200)+row*16; rrect(cr, x+5, y+5, w-10, h-8, 12); cr.set_source_rgba(*H_('#EADCC0', tod, 0.55)); cr.fill_preserve(); cr.set_source_rgba(*H_('#9C8763', tod, 0.7)); cr.set_line_width(2.5); cr.stroke(); x += w
            y += h; row += 1
        cr.move_to(0, 896); cr.line_to(Wd, 896); stroke(cr, OUT+(1,), 4)
        # Lela's house with the nest on the chimney
        cr.rectangle(-20, 420, 620, 500); fill_stroke(cr, H_('#F6F1E7', tod), 5); dabs(cr, rnd, 0, 430, 590, 910, H_('#E2D8C4', tod), 160, 12, 40, 0.25)
        cr.rectangle(-30, 396, 650, 34); fill_stroke(cr, H_('#FBF7EE', tod), 5)
        rrect(cr, 370, 640, 140, 280, 60); fill_stroke(cr, H_('#3E7CB1', tod), 5)
        for k in (46, 94): cr.move_to(370+k, 660); cr.line_to(370+k, 918); stroke(cr, H_('#2C5E8A', tod), 3)
        ell(cr, 486, 790, 8, 8); fill_stroke(cr, H_('#C9963B', tod), 3)
        rrect(cr, 120, 610, 130, 130, 8); fill_stroke(cr, (1, 0.83, 0.45, 1) if tod in ('late', 'sunset', 'night', 'blue') else H_('#2B3A4A', tod), 5)
        cr.move_to(185, 610); cr.line_to(185, 740); cr.move_to(120, 675); cr.line_to(250, 675); stroke(cr, H_('#3E7CB1', tod), 7)
        rrect(cr, 400, 250, 110, 160, 6); fill_stroke(cr, H_('#F3EDE1', tod), 5); rrect(cr, 388, 238, 134, 24, 6); fill_stroke(cr, H_('#FBF7EE', tod), 5)
        for k in range(60):
            xx = 455+rnd.uniform(-110, 110); yy = 214+rnd.uniform(-18, 22)-abs(xx-455)*0.08; a = rnd.uniform(-0.35, 0.35)
            cr.move_to(xx-46*math.cos(a), yy-46*math.sin(a)); cr.line_to(xx+46*math.cos(a), yy+46*math.sin(a)); stroke(cr, H_(rnd.choice(['#8E6B42', '#A98455', '#6B5030']), tod), 6)
        bougainvillea(cr, 620, 560, 120, tod, rnd); bougainvillea(cr, 640, 700, 95, tod, rnd); bougainvillea(cr, 585, 450, 90, tod, rnd)
        for x, f in ((760, '#D9462F'), (1850, '#E8B53C'), (2010, '#D9462F'), (2350, '#C2357A')): pot(cr, x, 905, 1.0, tod, rnd, f)
        x0, y0, x1, y1, n, sag = TER_G; rrect(cr, x1-9, y1-10, 18, 790-y1, 6); fill_stroke(cr, H_('#7A5A3A', tod), 4); cr.move_to(600, 430); cr.line_to(x0, y0); stroke(cr, OUT+(1,), 3); wire(cr, x0, y0, x1, y1, sag)
        # lemon tree in a big pot
        lx = 2180
        cr.move_to(lx, 860); cr.curve_to(lx-10, 780, lx+12, 720, lx, 640); stroke(cr, OUT+(1,), 26); cr.move_to(lx, 860); cr.curve_to(lx-10, 780, lx+12, 720, lx, 640); stroke(cr, H_('#7A5A3A', tod), 18)
        foliage_blob(cr, rnd, lx, 560, 150, [H_('#2F4A2A', tod), H_('#3E6B33', tod), H_('#5E8C3A', tod)], 50)
        for _ in range(16): ell(cr, lx+rnd.uniform(-120, 120), 555+rnd.uniform(-85, 75), 15, 12, 0.5); fill_stroke(cr, H_('#F2D03C', tod), 2.5)
        cr.move_to(lx-80, 830); cr.line_to(lx-58, 940); cr.line_to(lx+58, 940); cr.line_to(lx+80, 830); cr.close_path(); fill_stroke(cr, H_('#B5582F', tod), 4.5)
        rrect(cr, lx-88, 812, 176, 28, 8); fill_stroke(cr, H_('#C8733F', tod), 4.5)
    def fg(cr, tod): pass
    return dict(size=(Wd, Hd), layers=dict(back=back, main=main, fg=fg), ref=(1300, 650), gy=GY)

bgs.LOCS['den'] = L_den; bgs.LOCS['terrace'] = L_terrace
