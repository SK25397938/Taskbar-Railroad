import math
import os
import time

from PIL import Image, ImageDraw, ImageFont

X0, Y0, CWR, CHR = 20, -230, 2540, 660   # extra headroom above the loco for smoke
SS = 2
FPS, N, REVS = 25, 60, 1
YR = 415
R = 55.0
YC = YR - R
RC, L = 24.0, 125.0
DIST_LOOP = REVS * 2 * math.pi * R
HERE = os.path.dirname(os.path.abspath(__file__))
FRONT = [395.0, 507.5, 620.0, 732.5]
REAR = [935.0, 1047.5, 1160.0, 1272.5]
LEAD = [(175, 29.5), (310, 29.5)]
TRAIL = [(1418, 34.5), (1517, 34.5)]
TENDER_HUBS5 = [1987.3, 2078.9, 2170.5, 2262.1, 2353.7]
TENDER = [(1754, 33.5), (1885, 33.5)] + [(x, 33.5) for x in TENDER_HUBS5]
SMALL = LEAD + TRAIL + TENDER
ENG_F = dict(axles=FRONT, x0=215, x1=288, lr=90.0, phase=0.0)
ENG_R = dict(axles=REAR, x0=800, x1=879, lr=71.0, phase=1.2)
FW = K = SC = FH = CW = CH = 0
BODY = OVER = TRUCKS = None
OL, OLD = (92, 90, 96), (66, 63, 68)
RIV = (96, 94, 100)
STEEL, STEEL_D, STEEL_H = (88, 88, 94), (26, 25, 28), (114, 114, 120)
SBOX = (166, 174, 176)           # smokebox / panel gray (slightly green-blue)
DARK = (44, 40, 42)              # general black-brown

def setup(fw):
    global FW, K, SC, FH, CW, CH
    FW = fw
    K = fw / CWR
    SC = K * SS
    FH = int(round(CHR * K))
    CW, CH = FW * SS, FH * SS

def P(x, y):
    return ((x - X0) * SC, (y - Y0) * SC)

def lw(w):
    return max(1, int(round(w * SC)))

def rect(d, x0, y0, x1, y1, fill=None, r=0, ol=None, ow=1.5):
    box = [*P(x0, y0), *P(x1, y1)]
    kw = dict(fill=fill)
    if ol:
        kw.update(outline=ol, width=lw(ow))
    if r:
        d.rounded_rectangle(box, radius=r * SC, **kw)
    else:
        d.rectangle(box, **kw)

def circ(d, cx, cy, rad, fill=None, ol=None, ow=1.5):
    kw = dict(fill=fill)
    if ol:
        kw.update(outline=ol, width=lw(ow))
    d.ellipse([*P(cx - rad, cy - rad), *P(cx + rad, cy + rad)], **kw)

def poly(d, pts, fill=None, ol=None, ow=1.5):
    sp = [P(x, y) for x, y in pts]
    if fill is not None:
        d.polygon(sp, fill=fill)
    if ol:
        d.line(sp + [sp[0]], fill=ol, width=lw(ow), joint="curve")

def line(d, p0, p1, fill, w):
    d.line([P(*p0), P(*p1)], fill=fill, width=lw(w))

def bar(d, p0, p1, fill, w):
    line(d, p0, p1, fill, w)
    circ(d, p0[0], p0[1], w / 2, fill)
    circ(d, p1[0], p1[1], w / 2, fill)

def polyline(d, pts, fill, w):
    d.line([P(x, y) for x, y in pts], fill=fill, width=lw(w), joint="curve")
    for x, y in (pts[0], pts[-1]):
        circ(d, x, y, w / 2, fill)

def dots(d, p0, p1, step, r, fill):
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    n = max(1, int(math.hypot(dx, dy) // step))
    for i in range(n + 1):
        t = i / n
        circ(d, p0[0] + dx * t, p0[1] + dy * t, r, fill)

def hole(d, x0, y0, x1, y1):
    """Punch a transparent hole (shows the background, as in the reference)."""
    d.rectangle([*P(x0, y0), *P(x1, y1)], fill=(0, 0, 0, 0))

def rr_pts(x0, y0, x1, y1, r, n=6):
    pts = []
    for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts

def gpoly(img, pts, c0, c1, c_mid=None):
    """Fill a polygon with a vertical gradient (optionally with a mid colour)."""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    bx, by = P(min(xs), min(ys))
    bx, by = int(bx), int(by)
    w, h = int((max(xs) - min(xs)) * SC) + 2, int((max(ys) - min(ys)) * SC) + 2
    tile = Image.new("RGBA", (w, h))
    td = ImageDraw.Draw(tile)
    for j in range(h):
        t = j / max(1, h - 1)
        if c_mid is None:
            c = tuple(int(c0[i] + (c1[i] - c0[i]) * t) for i in range(3))
        elif t < 0.5:
            c = tuple(int(c0[i] + (c_mid[i] - c0[i]) * t * 2) for i in range(3))
        else:
            c = tuple(int(c_mid[i] + (c1[i] - c_mid[i]) * (t - 0.5) * 2) for i in range(3))
        td.line([(0, j), (w, j)], fill=c + (255,))
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).polygon([((x - min(xs)) * SC, (y - min(ys)) * SC) for x, y in pts], fill=255)
    img.paste(tile, (bx, by), mask)

def interp(pts, x):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return pts[-1][1] if x > pts[-1][0] else pts[0][1]

def font(size, bold=False):
    names = ["DejaVuSans-Bold.ttf", "arialbd.ttf"] if bold else ["DejaVuSans.ttf", "arial.ttf"]
    for base in ("/usr/share/fonts/truetype/dejavu/", ""):
        for n in names:
            try:
                return ImageFont.truetype(base + n, max(2, int(round(size * SC))))
            except OSError:
                pass
    return ImageFont.load_default()

def text(d, x, y, s, size, fill, bold=False):
    d.text(P(x, y), s, font=font(size, bold), fill=fill, anchor="mm")

def tracked(d, s, cx, cy, size, fill, width):
    f = font(size)
    ws = [f.getlength(c) for c in s]
    track = (width * SC - sum(ws)) / (len(s) - 1)
    x = (cx - X0) * SC - width * SC / 2
    for c, w in zip(s, ws):
        d.text((x, (cy - Y0) * SC), c, font=f, fill=fill, anchor="lm")
        x += w + track

def circle_hit(Pt, r1, C, r2):
    dx, dy = C[0] - Pt[0], C[1] - Pt[1]
    dd = max(math.hypot(dx, dy), 1e-6)
    a = (r1 * r1 - r2 * r2 + dd * dd) / (2 * dd)
    h = math.sqrt(max(r1 * r1 - a * a, 0.0))
    mx, my = Pt[0] + a * dx / dd, Pt[1] + a * dy / dd
    s1 = (mx + h * dy / dd, my - h * dx / dd)
    s2 = (mx - h * dy / dd, my + h * dx / dd)
    return s1 if s1[1] > s2[1] else s2

def vgrad(c0, c1):
    return c0, c1

def draw_tender(img, d):
    body = [(1678, 337), (1678, 176), (2086, 176), (2086, 163), (2427, 163), (2427, 337)]
    gpoly(img, body, (70, 67, 70), (34, 31, 33))
    poly(d, body, None, OLD, 1.4)
    tank = rr_pts(1703, 142, 2086, 182, 12)
    gpoly(img, tank, (108, 106, 112), (50, 47, 51))              # lit rounded tank top
    poly(d, tank, None, OLD, 1.2)
    rect(d, 1727, 127, 2086, 142, (36, 33, 35), ol=OLD, ow=1.2)    # deck strip
    for x in (1737, 1780, 1823, 1870):
        polyline(d, [(x - 5, 129), (x - 5, 123), (x + 5, 123), (x + 5, 129)], (30, 28, 30), 1.8)
    rect(d, 1893, 118, 1913, 137, (28, 26, 28), ol=OL, ow=1.2)
    line(d, (1703, 142), (1703, 105), (30, 28, 30), 3)
    polyline(d, [(1703, 108), (1722, 108), (1722, 130)], (30, 28, 30), 3)
    polyline(d, [(1687, 158), (1693, 158), (1703, 176)], (30, 28, 30), 2.4)
    line(d, (1915, 128), (2084, 128), (40, 37, 39), 2.2)
    rect(d, 2077, 108, 2089, 165, (30, 28, 30), ol=OL)
    line(d, (2108, 150), (2423, 150), (30, 28, 30), 2.8)
    for x in (2110, 2216, 2295, 2357, 2420):
        line(d, (x, 150), (x, 163), (30, 28, 30), 2.4)
    for x0 in (2118, 2216, 2310):
        rect(d, x0 + 3, 146, x0 + 33, 163, (28, 26, 28), ol=OL, ow=1.2)
        rect(d, x0 - 2, 144, x0 + 38, 148, (36, 33, 35), ol=OL, ow=1.0)
    for x in (1708, 1752, 1827, 1907, 1990, 2060):
        for y in range(146, 176, 6):
            circ(d, x, y, 1.1, RIV)
    for x in (1735, 1775, 1813, 1852, 1898, 1942, 1987, 2035):
        for y in range(193, 270, 8):
            circ(d, x, y, 1.15, RIV)
    for x in (2085, 2132, 2172, 2222, 2265, 2312, 2355, 2400):
        for y in range(170, 322, 11):
            circ(d, x, y, 1.15, RIV)
    for x in range(1700, 2426, 9):
        circ(d, x, 229, 1.0, RIV)
    for x in range(1873, 2426, 9):
        circ(d, x, 288, 1.0, RIV)
    for x in range(1706, 2086, 8):
        circ(d, x, 178, 1.0, RIV)
    line(d, (1987, 265), (2082, 190), (58, 55, 58), 1.4)
    rect(d, 1683, 280, 1727, 335, (52, 49, 52), ol=OLD, ow=1.0)
    rect(d, 1727, 277, 1868, 337, None, ol=OLD, ow=1.2)
    line(d, (1868, 277), (1868, 337), OLD, 1.2)
    rect(d, 1678, 331, 2427, 343, (24, 22, 24), ol=OLD, ow=1.0)
    for x in range(1690, 2420, 30):
        circ(d, x, 338, 1.6, RIV)
    tracked(d, "UNION PACIFIC", 2077, 240, 30, (205, 207, 212), 240)
    text(d, 1708, 297, "FIRE HOSE", 6.5, (214, 64, 70))
    text(d, 1708, 305, "ONLY", 6.5, (214, 64, 70))
    rect(d, 1658, 185, 1678, 262, (44, 41, 44), ol=OLD)
    rect(d, 1648, 288, 1678, 372, (30, 28, 30), ol=OL, ow=1.4)
    for y in range(296, 368, 9):
        line(d, (1648, y), (1678, y), OL, 1.3)
    polyline(d, [(1652, 372), (1652, 382), (1680, 382), (1680, 372)], (30, 28, 30), 2.4)
    poly(d, [(1678, 337), (1712, 337), (1704, 372), (1690, 372), (1678, 366)], (28, 26, 28), OLD, 1.0)
    # rear ladder block, light, coupler, hose
    rect(d, 2427, 157, 2465, 363, (44, 41, 44), ol=OLD, ow=1.2)
    line(d, (2431, 160), (2431, 360), (24, 22, 24), 3)
    line(d, (2461, 160), (2461, 360), (24, 22, 24), 3)
    for y in range(172, 360, 20):
        line(d, (2431, y), (2461, y), (24, 22, 24), 2.6)
        line(d, (2433, y + 2), (2459, y + 2), (66, 63, 66), 1.0)
    rect(d, 2432, 366, 2460, 388, None, ol=(24, 22, 24), ow=2.2)
    rect(d, 2450, 138, 2470, 153, (26, 24, 26), r=3, ol=OL, ow=1.0)
    line(d, (2459, 126), (2459, 140), (26, 24, 26), 3)
    rect(d, 2470, 156, 2474, 190, (26, 24, 26))
    circ(d, 2478, 172, 6.5, (28, 26, 28), OL, 1.0)
    circ(d, 2477, 172, 4.4, (78, 150, 80))
    rect(d, 2482, 352, 2512, 373, (92, 92, 98), r=2, ol=OLD, ow=1.0)
    rect(d, 2472, 354, 2492, 370, (40, 38, 40), r=2, ol=OL, ow=1.0)
    for x in range(2475, 2490, 4):
        line(d, (x, 355), (x, 369), (84, 84, 90), 1.2)
    polyline(d, [(2493, 372), (2500, 392), (2518, 398), (2530, 398)], (92, 92, 98), 5)
    polyline(d, [(2476, 366), (2486, 390), (2490, 405)], (30, 28, 30), 3.4)
    circ(d, 2475, 405, 3.2, (30, 28, 30))
    rect(d, 2488, 402, 2493, 410, (220, 222, 226), ol=(90, 90, 96), ow=0.8)

def draw_trailing(img, d):
    rect(d, 1330, 313, 1600, 327, (32, 29, 31), ol=OL, ow=1.2)
    rect(d, 1470, 322, 1590, 334, (28, 26, 28), ol=OLD, ow=1.0)
    hw = (1530, 314)
    circ(d, hw[0], hw[1], 11.5, None, (84, 82, 88), 2.0)
    circ(d, hw[0], hw[1], 3.2, (84, 82, 88))
    for a in range(0, 360, 40):
        line(d, hw, (hw[0] + 11 * math.cos(math.radians(a)), hw[1] + 11 * math.sin(math.radians(a))), (84, 82, 88), 1.3)
    line(d, (1530, 325), (1530, 335), (60, 58, 62), 2.4)
    rect(d, 1593, 340, 1627, 384, (30, 28, 30), r=8, ol=OL, ow=1.2)
    rect(d, 1608, 380, 1622, 398, (28, 26, 28), ol=OL, ow=1.0)
    rect(d, 1618, 336, 1690, 346, (30, 28, 30), ol=OL, ow=1.0)
    rect(d, 1610, 277, 1662, 287, (30, 28, 30), ol=OLD, ow=1.0)
    line(d, (1636, 296), (1636, 340), (28, 26, 28), 6)

def draw_frames(img, d):
    rect(d, 262, 291, 1500, 300, (36, 33, 35), ol=OL, ow=1.2)
    for x in range(280, 1490, 26):
        circ(d, x, 295.5, 1.4, RIV)
    rect(d, 784, 298, 806, 334, (30, 28, 30), ol=OL)
    circ(d, 795, 316, 8, (46, 43, 46), OL)
    for a in range(0, 360, 60):
        circ(d, 795 + 4.6 * math.cos(math.radians(a)), 316 + 4.6 * math.sin(math.radians(a)), 1.2, RIV)
    gpoly(img, [(262, 232), (1456, 232), (1456, 297), (262, 297)], (50, 46, 48), (30, 27, 29))
    hole(d, 806, 295, 900, 303)
    # running board rail (thick black band under the barrel) with stanchions
    rect(d, 548, 232, 1455, 242, (24, 22, 24), ol=None)
    line(d, (548, 233.5), (1455, 233.5), (70, 67, 70), 1.2)
    for x in range(560, 1450, 60):
        line(d, (x, 242), (x, 250), (26, 24, 26), 2.4)
    # tanks and long tube
    rect(d, 625, 243, 848, 283, (50, 46, 48), r=10, ol=(74, 71, 75), ow=1.4)
    rect(d, 860, 247, 1026, 283, (50, 46, 48), r=10, ol=(74, 71, 75), ow=1.4)
    rect(d, 1032, 252, 1126, 282, (46, 43, 45), r=8, ol=OLD, ow=1.2)
    for x in (678, 823, 872, 1014, 1040):
        line(d, (x, 243), (x, 286), (28, 26, 28), 3.4)
    rect(d, 548, 285, 790, 296, (36, 33, 35), ol=OLD, ow=1.0)
    rect(d, 790, 280, 1100, 293, (40, 37, 39), ol=OLD, ow=1.0)
    for x in range(800, 1100, 30):
        line(d, (x, 280), (x, 293), (26, 24, 26), 2.2)
    poly(d, [(548, 250), (625, 285), (625, 297), (548, 262)], (24, 22, 24), OL, 1.2)
    polyline(d, [(560, 292), (700, 292), (730, 304)], (60, 57, 60), 3.4)
    # gray lower cover under the smokebox
    poly(d, [(345, 262), (503, 262), (503, 276), (480, 282), (345, 282)], (118, 117, 122), OLD, 1.0)

def draw_front(img, d):
    poly(d, [(272, 272), (545, 272), (545, 298), (433, 298), (425, 305), (272, 305)], (36, 33, 35), OL, 1.4)
    line(d, (280, 280), (540, 280), (62, 59, 63), 1.4)
    # pilot (cowcatcher) - slanted plate with slats and top step + rod
    poly(d, [(49, 402), (65, 352), (110, 349), (110, 402)], (40, 37, 39), OL, 1.4)
    for k in range(7):
        line(d, (54 + k * 4, 398 - k * 9), (108, 398 - k * 9 + 0), (68, 65, 69), 1.2)
    rect(d, 58, 336, 112, 349, (32, 29, 31), ol=OL, ow=1.4)
    line(d, (66, 330), (112, 330), (30, 28, 30), 2.4)
    circ(d, 93, 329, 3.4, (30, 28, 30))
    for x in (100, 106):
        line(d, (x, 318), (x, 336), (30, 28, 30), 3)
    # front deck and machinery masses
    rect(d, 112, 262, 300, 292, (34, 31, 33), ol=OL, ow=1.4)
    poly(d, [(112, 285), (117, 268), (205, 266), (205, 340), (190, 374), (150, 374), (112, 340)], (38, 35, 37), OL, 1.4)
    rect(d, 142, 263, 190, 330, (30, 28, 30), ol=OL, ow=1.2)
    for y in range(272, 328, 6):
        line(d, (117, y), (127, y), (62, 59, 63), 1.4)         # coil ribs
    rect(d, 160, 322, 205, 355, (32, 29, 31), ol=OLD, ow=1.2)
    rect(d, 180, 300, 215, 318, (30, 28, 30), ol=OLD, ow=1.0)
    for x, y in ((150, 280), (170, 292), (186, 300), (150, 345), (180, 358)):
        circ(d, x, y, 3.4, (60, 57, 61), (26, 24, 26), 1.0)
    for x in (130, 142):
        line(d, (x, 330), (x - 2, 356), (24, 22, 24), 3)
    # handrail loop with board: left brace, top bar, right post, cross bar
    for col, w in (((84, 81, 85), 6.4), ((22, 20, 22), 3.6)):
        polyline(d, [(130, 261), (168, 212), (176, 208), (245, 208), (247, 224), (247, 273)], col, w)
    line(d, (178, 208), (178, 226), (22, 20, 22), 3.4)
    line(d, (187, 263), (253, 263), (22, 20, 22), 3.4)
    line(d, (185, 245), (207, 267), (22, 20, 22), 2.6)
    poly(d, [(158, 224), (185, 222), (185, 256), (176, 262), (160, 256)], (26, 24, 26), OL, 1.2)
    text(d, 172, 238, "4014", 9, (232, 232, 236), True)
    # lead truck frame
    rect(d, 140, 352, 342, 372, (32, 29, 31), ol=OL, ow=1.2)
    rect(d, 150, 378, 335, 392, (30, 28, 30), ol=OLD, ow=1.0)
    line(d, (288, 360), (362, 360), (88, 88, 94), 6)           # start of the rod bar

def draw_cylinders(img, d):
    for e in (ENG_F, ENG_R):
        x0, x1 = e["x0"], e["x1"]
        cxm = (x0 + x1) / 2
        circ(d, cxm - 4, 298, 27, (36, 33, 35), OL, 1.3)
        rect(d, x0, 307, x1, 393, (44, 40, 42), r=5, ol=(96, 93, 98), ow=1.5)
        rect(d, x0 + 4, 296, x1 - 4, 309, (38, 35, 37), ol=OL, ow=1.1)
        rect(d, x1, 352, x1 + 10, 368, (118, 118, 124), r=2, ol=OLD, ow=1.0)
        rect(d, x1 - 22, 336, x1 - 6, 352, None, ol=OLD, ow=1.3)
        line(d, (x0 + 6, 307), (x0 + 6, 393), (30, 28, 30), 2.2)
        line(d, (x1 - 6, 307), (x1 - 6, 393), (30, 28, 30), 2.2)
        for x in range(int(x0) + 12, int(x1) - 8, 11):
            circ(d, x, 313, 1.4, RIV)
            circ(d, x, 387, 1.4, RIV)
        for x in (x0 + 16, cxm, x1 - 16):
            line(d, (x, 393), (x - 1, 402), (26, 24, 26), 3)
        line(d, (cxm, 242), (cxm, 296), (84, 81, 85), 11)
        line(d, (cxm, 242), (cxm, 296), (30, 28, 30), 8)
    hole(d, 222, 295, 233, 305)         # background shows through the saddle notch

def draw_springs(img, d):
    for x in FRONT + REAR:
        for k, ln in enumerate((86, 80, 74, 67, 59, 50)):
            y = 297 + k * 2.6
            rect(d, x - ln / 2, y, x + ln / 2, y + 2.0, (28, 26, 29))
            line(d, (x - ln / 2 + 1, y + 0.3), (x + ln / 2 - 1, y + 0.3), (62, 60, 65), 0.7)
        rect(d, x - 9, 294, x + 9, 315, (34, 31, 34), ol=OL, ow=1.0)
        line(d, (x - 6, 300), (x + 6, 300), (70, 68, 73), 0.9)
        for sg in (-1, 1):
            px = x + sg * 37
            rect(d, px - 1.8, 291, px + 1.8, 322, (26, 24, 27), ol=OLD, ow=0.8)
            rect(d, px - 5.5, 290, px + 5.5, 294, (32, 30, 33), ol=OL, ow=0.8)
            rect(d, px - 4.5, 313, px + 4.5, 317, (32, 30, 33), ol=OL, ow=0.8)

def draw_smokebox(img, d):
    # body
    sb = [(284, 234), (284, 178), (292, 160), (313, 152), (313, 128), (333, 128), (333, 143),
          (457, 143), (459, 133), (547, 133), (547, 234)]
    gpoly(img, sb, (178, 187, 189), (142, 152, 154))
    poly(d, sb, None, (82, 86, 88), 1.4)
    lid = rr_pts(332, 117, 455, 143, 5)
    gpoly(img, lid, (176, 184, 186), (150, 159, 161))
    poly(d, lid, None, (96, 100, 102), 1.2)
    for x in (365, 433):
        line(d, (x, 118), (x, 142), (110, 116, 118), 1.8)
        for y in (124, 136):
            circ(d, x + 3, y, 1.0, (120, 126, 128))
    circ(d, 330, 122, 3.2, (150, 158, 160), (90, 94, 96), 1.0)
    poly(d, [(284, 234), (284, 178), (292, 160), (303, 154), (303, 234)], None, (128, 136, 138), 1.2)
    for y in range(168, 234, 9):
        circ(d, 292, y, 1.3, (112, 118, 120))
    rect(d, 303, 194, 333, 210, None, ol=(116, 124, 126), ow=1.6)
    rect(d, 306, 197, 330, 207, None, ol=(116, 124, 126), ow=1.0)
    rect(d, 388, 205, 408, 215, (232, 234, 236), ol=(70, 72, 74), ow=0.9)
    for yy in (208, 211):
        line(d, (390, yy), (406, yy), (50, 50, 54), 0.8)
    d.arc([*P(453, 206), *P(501, 254)], 180, 360, fill=(110, 118, 120), width=lw(1.6))
    d.arc([*P(461, 214), *P(493, 246)], 180, 360, fill=(120, 128, 130), width=lw(1.1))
    for a in range(180, 360, 18):
        circ(d, 477 + 21 * math.cos(math.radians(a)), 230 + 21 * math.sin(math.radians(a)), 1.2, (104, 110, 112))
    dots(d, (467, 142), (537, 167), 7, 1.1, (112, 118, 120))
    for y in range(136, 232, 8):
        circ(d, 540, y, 1.7, (92, 96, 98))
        circ(d, 535, y + 4, 1.3, (108, 114, 116))
    for x, y in ((488, 188), (512, 201), (447, 220)):
        circ(d, x, y, 2.0, None, (112, 118, 120), 1.0)
    # vertical door-hinge rod and top handrail with bulb stanchions
    line(d, (383, 113), (383, 240), (28, 26, 28), 2.8)
    for col, w in (((28, 26, 28), 3.2),):
        polyline(d, [(270, 233), (270, 192), (276, 174), (292, 160), (313, 153), (480, 153)], col, w)
    for x in (317, 399, 472):
        line(d, (x, 153), (x, 164), (28, 26, 28), 3.6)
        circ(d, x, 166, 3.4, (28, 26, 28))
    rect(d, 262, 233, 560, 241, (26, 24, 26), ol=None)
    rect(d, 270, 241, 548, 262, (38, 35, 37), ol=OLD, ow=1.0)
    line(d, (270, 262), (548, 262), (84, 82, 86), 1.4)
    polyline(d, [(397, 229), (460, 229), (505, 226), (540, 189)], (28, 26, 28), 3.8)
    polyline(d, [(547, 192), (533, 208), (531, 233)], (28, 26, 28), 3.8)
    line(d, (547, 130), (547, 192), (28, 26, 28), 3.4)
    for x in (466, 525):
        rect(d, x, 225, x + 8, 233, (46, 43, 46), ol=OLD, ow=0.9)
    # number plate (black with white text), gold bell marker, headlight
    poly(d, [(263, 146), (271, 126), (288, 146)], (214, 168, 50), (130, 98, 24), 1.0)
    rect(d, 273, 121, 313, 139, (22, 20, 22), ol=(60, 58, 62), ow=1.0)
    text(d, 293, 130.5, "X4014", 9.5, (240, 240, 244), True)
    rect(d, 275, 147, 297, 170, (24, 22, 24), r=4, ol=OL, ow=1.0)
    circ(d, 284, 154, 6.5, (232, 232, 236), (100, 98, 104), 1.2)
    circ(d, 284, 154, 2.6, (255, 255, 250))
    line(d, (278, 186), (292, 186), (28, 26, 28), 5)
    # gold bell and black valve on the top-right shoulder
    rect(d, 465, 119, 490, 131, (205, 150, 40), r=3, ol=(110, 80, 20), ow=1.0)
    rect(d, 458, 124, 467, 133, (24, 22, 24), r=1)
    polyline(d, [(500, 134), (500, 120), (508, 118), (516, 124)], (24, 22, 24), 4.4)
    circ(d, 502, 116, 4.2, (24, 22, 24))

BTOP = [(547, 131), (900, 130), (1300, 127), (1456, 124)]

def draw_boiler(img, d):
    ytop = lambda x: interp(BTOP, x)
    pts = [(547, 131), (900, 130), (1300, 127), (1456, 124), (1456, 233), (547, 233)]
    gpoly(img, pts, (64, 61, 65), (36, 32, 34), (50, 46, 49))
    poly(d, pts, None, OLD, 1.0)
    line(d, (549, 134), (1454, 127), (92, 90, 96), 1.3)
    for off, bold in ((24, 1.5), (59, 1.7)):         # lagging band lines + rivet rows
        line(d, (548, ytop(548) + off), (1454, ytop(1454) + off), (20, 18, 20), bold)
        for x in range(552, 1452, 8):
            circ(d, x, ytop(x) + off + 3.0, 0.95, RIV)
    line(d, (548, ytop(548) + 4), (1454, ytop(1454) + 4), (24, 22, 24), 1.2)
    for x in (650, 749, 848, 949, 1059, 1134, 1244, 1340):
        line(d, (x, ytop(x) + 6), (x, 231), (28, 26, 28), 1.8)
        for y in range(int(ytop(x)) + 16, 230, 14):
            circ(d, x + 4.5, y, 1.15, RIV)
            circ(d, x - 4.5, y, 1.15, RIV)
    # access doors and small hatches (double border, latch squares)
    for x0, x1 in ((592, 642), (657, 705), (975, 1050), (1062, 1130), (1252, 1332)):
        rect(d, x0, 175, x1, 205, None, ol=(30, 28, 30), ow=1.4)
        rect(d, x0 + 2, 177, x1 - 2, 203, None, ol=(66, 63, 66), ow=0.9)
        circ(d, x0 + 5, 180, 1.4, RIV)
        circ(d, x0 + 5, 200, 1.4, RIV)
    for x0 in (710, 1062):
        for y0 in (168, 192):
            rect(d, x0, y0, x0 + 20, y0 + 14, None, ol=(30, 28, 30), ow=1.2)
            rect(d, x0 + 3, y0 + 3, x0 + 17, y0 + 11, None, ol=(66, 63, 66), ow=0.8)
    # hanging stanchion bulbs under the first band
    for x in (595, 722, 828, 1075, 1210, 1300):
        line(d, (x, ytop(x) + 24), (x, ytop(x) + 36), (24, 22, 24), 3.6)
        circ(d, x, ytop(x) + 37, 3.4, (24, 22, 24))
    # turret fittings near the cab
    rect(d, 1252, 114, 1296, 146, (30, 28, 30), r=3, ol=OL, ow=1.2)
    for x in (1262, 1274, 1286):
        circ(d, x, 112, 4, (36, 33, 36), OL, 1.0)
    rect(d, 1246, 124, 1302, 130, (24, 22, 24), ol=OLD, ow=0.9)
    line(d, (1249, 140), (1299, 140), (80, 77, 81), 2)
    # domes: trapezoids narrowing toward the base, rounded shoulders
    def dome(xa, xb, xc, xd, ytop_, ybot, r=8):
        pts = [(xa + r * 0.4, ytop_ + r * 0.3), (xa + r, ytop_), (xb - r, ytop_), (xb - r * 0.4, ytop_ + r * 0.3),
               (xd, ybot), (xc, ybot)]
        gpoly(img, pts, (74, 71, 75), (30, 27, 29))
        poly(d, pts, None, (112, 109, 114), 1.5)
        line(d, (xa + r, ytop_ + 2.5), (xb - r, ytop_ + 2.5), (118, 116, 122), 1.3)
    dome(577, 725, 598, 702, 121, 162)
    dome(958, 1125, 979, 1104, 121, 162)
    dome(1304, 1455, 1322, 1440, 121, 162)
    # smaller second dome: bowl-shaped bottom
    d2 = [(770, 119), (780, 117), (836, 117), (846, 119), (840, 130), (820, 141), (796, 141), (776, 130)]
    gpoly(img, d2, (74, 71, 75), (30, 27, 29))
    poly(d, d2, None, (112, 109, 114), 1.4)
    for x in (785, 833):
        line(d, (x, 117), (x, 113), (26, 24, 26), 2.6)
    for x0, x1 in ((592, 683), (975, 1090), (1320, 1440)):
        line(d, (x0 + 20, 134), (x1 - 20, 134), (36, 33, 36), 1.4)
        for x in range(int(x0) + 14, int(x1) - 8, 12):
            circ(d, x, 157, 1.3, (96, 94, 100))
    # brass safety valves, whistle
    for cx, cy, rx, ry in ((872, 121, 9, 10), (894, 121, 9, 10), (916, 122, 9, 10), (934, 126, 5, 7)):
        d.ellipse([*P(cx - rx, cy - ry), *P(cx + rx, cy + ry)], fill=(214, 164, 44),
                  outline=(120, 90, 20), width=lw(1.1))
        line(d, (cx - rx + 3, cy - ry + 3), (cx - rx + 3, cy + ry - 4), (244, 214, 120), 1.4)
    rect(d, 920, 108, 930, 121, (28, 26, 28), r=2)
    rect(d, 856, 128, 940, 134, (28, 26, 28))

def draw_panel(img, d):
    rect(d, 1129, 232, 1473, 297, (152, 162, 164), r=5, ol=(70, 74, 76), ow=1.4)
    gpoly(img, [(1131, 242), (1471, 242), (1471, 295), (1131, 295)], (160, 170, 172), (140, 150, 152))
    rect(d, 1129, 232, 1473, 244, (30, 28, 30))
    for y in range(251, 295, 7):
        for x in range(1138, 1470, 7):
            circ(d, x, y, 1.1, (100, 110, 112))
    for cx, cy in ((1160, 264), (1214, 262), (1290, 259), (1342, 268), (1404, 263), (1446, 262)):
        circ(d, cx, cy, 10, (148, 158, 160), (96, 106, 108), 1.3)
        circ(d, cx, cy, 4.5, None, (104, 114, 116), 1.1)
        for a in range(0, 360, 60):
            circ(d, cx + 7 * math.cos(math.radians(a)), cy + 7 * math.sin(math.radians(a)), 1.2, (92, 102, 104))
    for x in (1150, 1210, 1280, 1380):
        poly(d, [(x, 287), (x + 8, 287), (x + 4, 293)], None, (96, 106, 108), 1.0)
    line(d, (1129, 234), (1472, 234), (24, 22, 24), 3)
    for pts in ([(1362, 236), (1362, 262), (1384, 283), (1444, 283)],
                [(1394, 240), (1394, 258), (1414, 273), (1460, 273)],
                [(1425, 240), (1425, 252), (1440, 262), (1470, 262)]):
        polyline(d, pts, (90, 88, 94), 9)
        polyline(d, pts, (22, 20, 22), 6.0)
    for x, y in ((1362, 262), (1394, 258), (1420, 283)):
        rect(d, x - 5, y - 3, x + 5, y + 3, (50, 47, 50), ol=OL, ow=1.0)
    rect(d, 1129, 296, 1480, 306, (28, 26, 28), ol=OLD, ow=1.0)
    rect(d, 1400, 288, 1480, 297, (30, 28, 30))
    rect(d, 1390, 238, 1404, 262, None, ol=OLD, ow=0.9)

def draw_cab(img, d):
    # cab body
    cab = [(1457, 160), (1622, 160), (1622, 308), (1457, 308)]
    gpoly(img, cab, (58, 54, 57), (36, 32, 34))
    poly(d, cab, None, OLD, 1.2)
    # roof: flat top y~120, rear overhang with concave curve into the back wall
    roof = [(1455, 146), (1466, 128), (1475, 120), (1677, 120), (1680, 126), (1677, 145),
            (1664, 148), (1648, 152), (1634, 157), (1622, 163), (1457, 163)]
    gpoly(img, roof, (104, 102, 107), (44, 40, 43))
    poly(d, roof, None, OL, 1.3)
    line(d, (1480, 123.5), (1674, 123.5), (146, 144, 150), 1.2)
    rect(d, 1482, 153, 1613, 162, (26, 24, 26), ol=OLD, ow=1.1)
    for x in (1458, 1487, 1533, 1577, 1618):
        line(d, (x, 121), (x, 148), (30, 28, 30), 1.8)
        for y in range(125, 147, 7):
            circ(d, x + 3, y, 1.0, RIV)
    rect(d, 1487, 113, 1508, 120, (34, 31, 34), ol=OLD, ow=0.9)
    for x in range(1486, 1660, 9):
        circ(d, x, 148, 1.0, RIV)
    line(d, (1660, 110), (1660, 118), (28, 26, 28), 2.0)
    # front pillar windows
    rect(d, 1462, 175, 1472, 185, (164, 202, 232), ol=(26, 24, 26), ow=1.0)
    rect(d, 1457, 186, 1472, 204, (240, 242, 246), ol=(26, 24, 26), ow=1.0)
    poly(d, [(1457, 196), (1466, 188), (1472, 188), (1472, 192), (1462, 199)], (120, 120, 126))
    # main window: 4 blue panes + open white pane
    rect(d, 1511, 174, 1609, 223, (22, 20, 22), ol=(60, 57, 60), ow=1.0)
    rect(d, 1513, 176, 1518, 221, (236, 238, 242))
    for (x0, y0, x1, y1) in ((1519, 177, 1547, 197), (1519, 201, 1547, 221), (1580, 177, 1606, 197), (1580, 201, 1606, 221)):
        gpoly(img, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], (210, 228, 244), (110, 168, 222))
    rect(d, 1551, 175, 1577, 221, (252, 252, 254))
    line(d, (1513, 199), (1609, 199), (22, 20, 22), 2.8)
    line(d, (1548.5, 175), (1548.5, 221), (22, 20, 22), 2.2)
    line(d, (1578.5, 175), (1578.5, 221), (22, 20, 22), 2.2)
    # number, stencil, herald
    text(d, 1555, 239, "4014", 27, (206, 208, 212), True)
    text(d, 1556, 254.5, "4-8-8-4 - 4-8-8-4   540 DB", 5.2, (160, 160, 166))
    text(d, 1610, 254.5, "UP", 5.0, (150, 150, 156))
    for y in range(168, 300, 10):
        circ(d, 1481, y, 1.2, RIV)
        circ(d, 1617, y, 1.2, RIV)
    rect(d, 1485, 262, 1498, 300, None, ol=OLD, ow=0.9)
    # steps and grab irons, lower ledge
    rect(d, 1457, 296, 1622, 311, (30, 28, 30), ol=OL, ow=1.2)
    for y in (318, 332):
        rect(d, 1586, y, 1625, y + 5, (30, 28, 30), ol=OL, ow=1.0)
    line(d, (1604, 296), (1604, 340), (26, 24, 26), 3)
    polyline(d, [(1470, 300), (1470, 320), (1488, 320)], (30, 28, 30), 3.8)
    circ(d, 1488, 322, 3.8, (196, 188, 150), OL, 0.9)
    # gangway rails to the tender
    rect(d, 1622, 278, 1660, 286, (30, 28, 30), ol=OLD, ow=0.9)
    poly(d, [(1622, 286), (1660, 286), (1664, 300), (1622, 300)], (28, 26, 28), OLD, 0.9)

def hexpoly(d, cx, cy, r, fill, ol=None, ow=1.0, rot=math.pi / 6):
    pts = [(cx + r * math.cos(rot + k * math.pi / 3), cy + r * math.sin(rot + k * math.pi / 3)) for k in range(6)]
    poly(d, pts, fill, ol, ow)

def hexboss(d, x, y, r):
    # crank-pin boss with hex nut (kept subtle, like the reference)
    circ(d, x, y, r + 2.0, (38, 36, 39), (78, 78, 84), 1.2)
    hexpoly(d, x, y, r, (90, 90, 96), (28, 27, 30), 1.1)
    circ(d, x, y, r * 0.34, (72, 72, 78), (58, 58, 64), 0.8)

def journal(d, hx, hy, rh):
    s = rh / 9.7
    rect(d, hx - 17 * s, hy - 17 * s, hx + 17 * s, hy + 13 * s, (28, 26, 28), r=3 * s, ol=(84, 81, 86), ow=1.2)
    rect(d, hx - 13.5 * s, hy - 13.5 * s, hx + 13.5 * s, hy + 10.5 * s, None, ol=(60, 57, 61), ow=0.9)
    for sg in (-1, 1):
        ear = [(2.5, -14), (13, -14), (13, -10.5), (10, -10.5), (10, -7.5), (7, -7.5), (7, -4.5), (4, -4.5)]
        poly(d, [(hx + sg * a * s, hy + b * s) for a, b in ear], (88, 85, 90), (44, 41, 45), 0.8)
        line(d, (hx + sg * 3 * s, hy - 12 * s), (hx + sg * 12 * s, hy - 12 * s), (122, 120, 126), 0.9)
    circ(d, hx, hy, rh + 1.3, (22, 20, 22))
    circ(d, hx, hy, rh, (206, 211, 219), (126, 130, 138), 1.2)
    for k in range(10):
        a = 2 * math.pi * k / 10 + 0.1
        circ(d, hx + (rh - 2.3 * s) * math.cos(a), hy + (rh - 2.3 * s) * math.sin(a), 1.15 * s, (110, 114, 122))
    circ(d, hx, hy, rh * 0.58, None, (170, 174, 182), 0.8)
    circ(d, hx, hy, rh * 0.18, (176, 180, 188))
    d.arc([*P(hx - 4 * s, hy + 4.5 * s), *P(hx + 4 * s, hy + 9.5 * s)], 0, 180, fill=(104, 108, 116), width=lw(0.9))
    circ(d, hx, hy + 6.8 * s, 0.9 * s, (104, 108, 116))

def arch(d, hx, hy, s, bolts=True):
    rect(d, hx - 31 * s, hy - 36 * s, hx + 31 * s, hy - 6 * s, (34, 31, 33), r=14 * s, ol=(92, 89, 94), ow=1.3)
    rect(d, hx - 26 * s, hy - 31 * s, hx + 26 * s, hy - 8 * s, (22, 20, 23), r=11 * s, ol=(56, 53, 57), ow=0.9)
    if bolts:
        for sg in (-1, 1):
            circ(d, hx + sg * 5.6 * s, hy - 24 * s, 2.9 * s, (24, 22, 24), (88, 85, 90), 1.0)
            circ(d, hx + sg * 5.6 * s, hy - 24 * s, 1.1 * s, (86, 84, 90))

def small_tire(d, cx, cy, rad):
    circ(d, cx, cy, rad, (106, 105, 111))
    circ(d, cx, cy, rad - 4.0, (50, 47, 50))
    circ(d, cx, cy, rad - 5.2, (76, 74, 80))
    circ(d, cx, cy, rad - 7.5, (44, 41, 43))

def pedestal(d, hx, hy, s=1.0):
    """Axle-guide pedestal jaws with wear plates and a binder under the journal box."""
    for sg in (-1, 1):
        x = hx + sg * 20.0 * s
        rect(d, x - 3.4 * s, hy - 30 * s, x + 3.4 * s, hy + 15 * s, (32, 29, 32), ol=(84, 81, 86), ow=0.9)
        line(d, (x - sg * 1.1 * s, hy - 28 * s), (x - sg * 1.1 * s, hy + 12 * s), (66, 64, 69), 0.8)
        for yy in (-25, -6, 9):
            circ(d, x, hy + yy * s, 0.95 * s, (116, 114, 120))
    rect(d, hx - 25 * s, hy + 14 * s, hx + 25 * s, hy + 19 * s, (28, 26, 29), ol=(84, 81, 86), ow=0.9)
    for sg in (-1, 1):
        circ(d, hx + sg * 22 * s, hy + 16.5 * s, 1.0 * s, (122, 120, 126))
    # journal-box lid hinge and oil filler on top of the box
    rect(d, hx - 6 * s, hy - 20.5 * s, hx + 6 * s, hy - 17 * s, (46, 43, 47), ol=OL, ow=0.8)
    circ(d, hx + 3.2 * s, hy - 19 * s, 1.0 * s, (150, 148, 154))

def coil(d, cx, y0, y1, w, turns, bulge=0.0):
    """Helical coil spring between two seat plates (front strands only)."""
    for ya in (y0 - 2.6, y1):
        rect(d, cx - w / 2 - 2.6, ya, cx + w / 2 + 2.6, ya + 2.6, (46, 43, 47), ol=(96, 94, 100), ow=0.8)
    rect(d, cx - w / 2, y0, cx + w / 2, y1, (14, 12, 15))
    step = (y1 - y0) / turns
    for i in range(turns):
        ya = y0 + i * step
        p0, p1 = (cx - w / 2 - bulge, ya + step * 0.08), (cx + w / 2 + bulge, ya + step * 0.92)
        line(d, p0, p1, (22, 20, 23), 3.1)
        line(d, p0, p1, (126, 124, 132), 2.0)
        line(d, (p0[0], p0[1] - 0.6), (p1[0], p1[1] - 0.6), (190, 188, 196), 0.6)

def shoe(d, hx, hy, rad, side, off):
    """Curved cast-iron brake shoe hugging the tread; side=+1 right of hub, -1 left."""
    outer, inner = [], []
    for k in range(9):
        t = math.radians(-20 + 42 * k / 8)
        ang = t if side > 0 else math.pi - t
        outer.append((hx + math.cos(ang) * (rad + 7.5) + off, hy + math.sin(ang) * (rad + 7.5)))
        inner.append((hx + math.cos(ang) * (rad + 1.0) + off, hy + math.sin(ang) * (rad + 1.0)))
    poly(d, inner + outer[::-1], (30, 28, 31), (98, 96, 102), 0.9)

def brake_pair(d, hxa, hxb, hy, rad, sway, head_w=3.5):
    xa, xb = hxa + rad + 4.5, hxb - rad - 4.5
    shoe(d, hxa, hy, rad, +1, sway * 0.5)
    shoe(d, hxb, hy, rad, -1, -sway * 0.5)
    if xb - xa > 24:
        rect(d, xa + 3 + sway * 0.5, hy + 1, xb - 3 - sway * 0.5, hy + 7, (30, 28, 31), ol=(88, 85, 90), ow=0.8)
    for x in (xa + 4 + sway * 0.5, xb - 4 - sway * 0.5):
        rect(d, x - head_w, hy - 5, x + head_w, hy + 11, (38, 35, 39), ol=OL, ow=0.8)
        circ(d, x, hy + 4, 1.4, (126, 124, 130))
        line(d, (x, hy - 5), (x - sway * 0.3, hy - 22), (26, 24, 27), 2.0)      # hanger link
        circ(d, x - sway * 0.3, hy - 22, 1.6, (110, 108, 114))

def lead_truck(img, d):
    for x, r in LEAD:
        yh = YR - r
        circ(d, x, yh, 12.5, (34, 31, 33), (88, 85, 90), 1.2)
        journal(d, x, yh, 8.4)
    rect(d, 175, 392, 310, 399, (30, 28, 30), ol=OL, ow=1.0)
    for x in range(184, 306, 12):
        circ(d, x, 395.5, 1.0, (120, 118, 124))
    for sg, x in ((1, 175), (-1, 310)):
        poly(d, [(x + sg * 8, 392), (x + sg * 30, 392), (x + sg * 8, 376)], (32, 29, 32), OL, 0.9)
    # equalizer link running to the centre spring plank
    line(d, (175, 386), (242, 378), (40, 38, 41), 2.4)
    line(d, (310, 386), (242, 378), (40, 38, 41), 2.4)
    circ(d, 242, 378, 3.0, (30, 28, 30), (110, 108, 114), 0.9)

def tender_truck2(img, d, hx1=1754.0, hx2=1885.0, hy=382.0):
    # cast frame with spring plank, bolster, side bearings
    rect(d, hx1 - 42, hy - 12, hx2 + 42, hy + 14, (30, 28, 30), r=4, ol=OL, ow=1.3)
    rect(d, hx1 + 24, hy - 31, hx2 - 24, hy - 11, (38, 35, 37), r=5, ol=OL, ow=1.2)
    for x in range(int(hx1 - 34), int(hx2 + 36), 15):
        circ(d, x, hy - 8, 1.1, (116, 114, 120))
        circ(d, x, hy + 10, 1.1, (116, 114, 120))
    cx = (hx1 + hx2) / 2
    for hx in (hx1, hx2):
        arch(d, hx, hy, 1.0, bolts=False)
        pedestal(d, hx, hy, 1.0)
    rect(d, cx - 12, hy - 41, cx + 12, hy - 30, (34, 31, 33), ol=OL, ow=1.0)
    circ(d, cx, hy - 22, 4.4, (28, 26, 28), (88, 85, 90), 1.0)            # centre plate
    for sg in (-1, 1):                                                       # side bearings
        rect(d, cx + sg * 30 - 6, hy - 27, cx + sg * 30 + 6, hy - 19, (28, 26, 28), r=2, ol=OL, ow=0.9)
    for sg in (-1, 1):                                                       # swing hangers
        x = cx + sg * 16
        line(d, (x, hy - 30), (x + sg * 1.5, hy - 12), (96, 94, 100), 2.4)
        circ(d, x, hy - 30, 1.6, (150, 148, 154))
        circ(d, x + sg * 1.5, hy - 12, 1.6, (150, 148, 154))
    rect(d, cx - 16, hy - 8, cx + 16, hy + 8, (30, 28, 30), ol=OLD, ow=1.0)
    rect(d, cx - 10, hy - 4, cx + 10, hy + 4, None, ol=(60, 57, 61), ow=0.8)
    rect(d, hx1 + 26, hy + 10, hx2 - 26, hy + 14, (22, 20, 22), ol=OLD, ow=0.8)
    for hx in (hx1, hx2):
        journal(d, hx, hy, 9.7)
    for x in (hx1 - 40, hx2 + 40):
        line(d, (x, hy + 10), (x - 1, hy + 21), (26, 24, 26), 2.4)

def tender_group5(img, d, hy=382.0):
    hxs = TENDER_HUBS5
    x0, x1 = hxs[0] - 44, hxs[-1] + 38
    poly(d, [(x0 + 6, hy - 38), (x1, hy - 38), (x1, hy + 14), (x0 + 4, hy + 14), (x0, hy - 6), (x0 + 2, hy - 28)],
         (34, 31, 33), OL, 1.3)
    rect(d, x0 + 6, hy - 14, x1, hy - 8, (28, 26, 28))
    for hx in hxs:
        circ(d, hx, hy - 25.6, 24.4, (18, 16, 18), (98, 95, 100), 1.6)
        for sg in (-1, 1):
            cres = [(24, -22), (20, -30), (12, -34), (9, -30), (14, -26), (17, -20), (14, -12), (20, -10)]
            poly(d, [(hx + sg * a, hy + b) for a, b in cres], (92, 89, 94), (50, 47, 51), 0.8)
            for k in range(4):
                line(d, (hx + sg * 12, hy - 30 + k * 4.5), (hx + sg * 16.5, hy - 28.5 + k * 4.5), (58, 55, 59), 1.0)
        circ(d, hx, hy - 35.5, 4.2, (30, 28, 30), (90, 87, 92), 1.0)
        line(d, (hx - 1.4, hy - 38), (hx - 1.4, hy - 33), (84, 82, 88), 0.8)
        line(d, (hx + 1.4, hy - 38), (hx + 1.4, hy - 33), (84, 82, 88), 0.8)
    for a, b in zip(hxs, hxs[1:]):
        bx = (a + b) / 2
        circ(d, bx, hy - 7.5, 5.8, (24, 22, 24), (80, 78, 84), 1.2)
        circ(d, bx, hy - 7.5, 2.2, (60, 58, 64))
    for hx in hxs:
        pedestal(d, hx, hy, 0.82)
        journal(d, hx, hy, 9.7)
    # frame bolt rows, brake cylinder + pull rod on the leading end
    for x in range(int(x0 + 14), int(x1 - 6), 13):
        circ(d, x, hy - 36, 1.0, (120, 118, 124))
        circ(d, x, hy + 12, 1.0, (120, 118, 124))
    rect(d, x0 - 34, hy - 4, x0 - 2, hy + 8, (36, 33, 37), r=4, ol=(96, 94, 100), ow=1.1)
    rect(d, x0 - 40, hy - 1, x0 - 34, hy + 5, (110, 108, 114), r=1, ol=OLD, ow=0.8)
    line(d, (x0 - 2, hy + 2), (x0 + 12, hy + 2), (120, 118, 124), 2.6)
    circ(d, x0 + 12, hy + 2, 2.0, (150, 148, 154))
    rect(d, x0 - 1, hy + 3, x0 + 8, hy + 14, (30, 28, 30), ol=OLD, ow=0.8)
    rect(d, x0 - 4, 330, x1 + 2, 343, (24, 22, 24), ol=OLD, ow=1.0)
    for x in range(int(x0), int(x1), 30):
        circ(d, x, 338, 1.6, RIV)

def trailing_truck(img, d, hx1=1418.0, hx2=1517.0, hy=380.5):
    s = 12.0 / 9.7
    rect(d, hx1 - 62, hy - 27, hx2 + 44, hy + 12, (30, 28, 30))
    for col, w in (((92, 89, 94), 15.0), ((32, 29, 31), 12.6)):
        polyline(d, [(hx1 - 72, hy - 4), (hx1 - 46, hy - 22), (hx1 - 22, hy - 29), (hx2 + 32, hy - 29),
                     (hx2 + 52, hy - 22), (hx2 + 66, hy - 2), (hx2 + 76, hy + 12)], col, w)
    # frame bolt line along the curved arm and a spring-plank with gussets
    for x in range(int(hx1 - 18), int(hx2 + 30), 14):
        circ(d, x, hy - 29, 1.15, (130, 128, 134))
    rect(d, hx1 + 38, hy - 14, hx1 + 62, hy - 3, (26, 24, 26), r=4, ol=(86, 83, 88), ow=1.1)
    for x, y in ((hx1 + 32, hy - 7), (hx1 + 70, hy - 7), (hx1 - 31, hy - 6), (hx2 + 30, hy + 4)):
        circ(d, x, y, 3.4, (24, 22, 24), (90, 87, 92), 1.0)
        circ(d, x, y, 1.2, (88, 86, 92))
    for hx in (hx1, hx2):
        arch(d, hx, hy, s * 0.98, bolts=False)
        pedestal(d, hx, hy, s * 0.98)
    for hx in (hx1, hx2):
        journal(d, hx, hy, 12.0)
    # radius bar, equalizer hanger links, cast bracket on the front
    bar(d, (hx1 - 66, hy - 10), (hx1 - 98, hy - 30), (40, 38, 41), 4.0)
    for hx in (hx1, hx2):
        for sg in (-1, 1):
            line(d, (hx + sg * 27, hy - 36), (hx + sg * 29, hy - 22), (110, 108, 114), 2.0)
    rect(d, hx1 - 66, hy + 10, hx2 + 48, hy + 15, (24, 22, 24), ol=OLD, ow=0.9)
    for x in range(int(hx1 - 58), int(hx2 + 44), 12):
        circ(d, x, hy + 12.5, 0.9, (120, 118, 124))

def draw_trucks(img, d):
    lead_truck(img, d)
    trailing_truck(img, d)
    tender_truck2(img, d)
    tender_group5(img, d)



def small_ang(f, rad):
    """Crank-free wheels: spin with the ground; loop closes with 24-fold symmetric patterns."""
    k = round(24 * R / rad)
    return 0.5 - 2 * math.pi * (k / 24.0) * f / N

def small_wheel_dyn(d, cx, cy, rad, ang):
    circ(d, cx, cy, rad, (96, 96, 102))                        # tyre
    circ(d, cx, cy, rad - 2.8, (24, 22, 25))                   # flange shadow
    circ(d, cx, cy, rad - 4.0, (62, 60, 66))                   # tread band
    circ(d, cx, cy, rad - 6.6, (34, 31, 34))
    circ(d, cx, cy, rad - 7.6, (48, 45, 49))                   # plate web
    circ(d, cx, cy, rad * 0.77, None, (26, 24, 27), 1.0)       # stiffening rib
    nh = 8 if rad > 31 else 6
    for i in range(nh):
        a = ang + 2 * math.pi * i / nh
        x, y = cx + math.cos(a) * rad * 0.55, cy + math.sin(a) * rad * 0.55
        ellipse_rot(d, x, y, 0.15 * rad, 0.085 * rad, a, (20, 18, 21), (10, 8, 11))
    circ(d, cx, cy, rad * 0.31, (72, 70, 76), (22, 20, 23), 1.0)   # hub boss
    for i in range(6):
        a = ang + 2 * math.pi * i / 6 + 0.26
        circ(d, cx + math.cos(a) * rad * 0.22, cy + math.sin(a) * rad * 0.22, 1.5, (126, 124, 130), (30, 28, 31), 0.6)


def bogie_dynamic(d, f):
    ph = 2 * math.pi * f / N
    sway = 1.6 * math.sin(ph * 3)
    # ---- tender front truck: journal springs and brake gear
    hy = 382.0
    for i, hx in enumerate((1754.0, 1885.0)):
        fl = 0.9 * math.sin(ph * 3 + i * 0.9)
        for sg in (-1, 1):
            coil(d, hx + sg * 11, hy - 30 + fl, hy - 18, 8.5, 3, bulge=abs(fl) * 0.5)
    brake_pair(d, 1754.0, 1885.0, hy, 33.5, sway)
    cx = (1754.0 + 1885.0) / 2
    rect(d, cx - 2.4, hy - 28, cx + 2.4, hy + 10, (34, 31, 35), ol=OL, ow=0.8)         # truck brake lever
    for yy in (-24, -6, 8):
        circ(d, cx, hy + yy, 1.6, (150, 148, 154))
    # ---- tender rear group: brake shoes between every pair
    for a, b in zip(TENDER_HUBS5, TENDER_HUBS5[1:]):
        brake_pair(d, a, b, hy, 33.5, sway, head_w=2.6)
    # ---- trailing truck
    hy = 380.5
    for i, hx in enumerate((1418.0, 1517.0)):
        fl = 1.1 * math.sin(ph * 3 + 1.4 + i * 0.8)
        for sg in (-1, 1):
            coil(d, hx + sg * 17, hy - 37 + fl, hy - 23, 11, 4, bulge=abs(fl) * 0.5)
    fl = 1.0 * math.sin(ph * 3 + 0.6)
    coil(d, 1468, hy - 26 + fl, hy - 16, 13, 3, bulge=abs(fl) * 0.5)
    # ---- lead truck: centre spring plank
    fl = 0.8 * math.sin(ph * 3 + 2.0)
    coil(d, 242, 366 + fl, 375, 11, 3, bulge=abs(fl) * 0.4)


def make_body():
    img = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    draw_tender(img, d)
    draw_trailing(img, d)
    draw_frames(img, d)
    draw_front(img, d)
    draw_cylinders(img, d)
    draw_springs(img, d)
    draw_smokebox(img, d)
    draw_boiler(img, d)
    draw_panel(img, d)
    draw_cab(img, d)
    return img


def make_trucks():
    img = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    draw_trucks(img, d)
    return img


def make_over():
    # brake hangers and shoes in front of the driver wheels
    img = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for e in (FRONT, REAR):
        for xa, xb in zip(e, e[1:]):
            mx = (xa + xb) / 2
            rect(d, mx - 1.6, 300, mx + 1.6, 392, (26, 24, 27))
            rect(d, mx - 4.5, 376, mx + 4.5, 382, (30, 28, 31), ol=OLD, ow=0.7)
    for x in FRONT + REAR:
        rect(d, x - R - 6, YC - 14, x - R + 2, YC + 14, (34, 31, 33), r=2, ol=OL, ow=1.1)
        line(d, (x - R - 2, 310), (x - R - 2, YC - 14), (60, 57, 60), 2.4)
    return img

# ------------------------------------------------------------------ moving parts
def lens(d, cx, cy, rad, ang, fill, ol):
    pts = []
    for i in range(20):
        t = 2 * math.pi * i / 20
        u, v = 0.20 * rad * math.cos(t), 0.115 * rad * math.sin(t)
        rr = 0.64 * rad + v
        pts.append((cx + math.cos(ang) * rr - math.sin(ang) * u,
                    cy + math.sin(ang) * rr + math.cos(ang) * u))
    poly(d, pts, fill, ol, 1.0)


def wheel(d, cx, cy, rad, ang):
    # ang = direction of the crank pin. Layout measured from the reference:
    # thin light tire ring, nearly black disc, keyhole web from hub to pin,
    # radial lens holes, small round holes and a circular-segment counterweight.
    circ(d, cx, cy, rad, (80, 80, 86))                              # tire edge
    circ(d, cx, cy, rad - 3.8, (20, 18, 21))
    circ(d, cx, cy, rad - 5.0, (42, 40, 43))                        # tire band
    circ(d, cx, cy, rad - 9.0, (24, 22, 25))
    circ(d, cx, cy, rad - 9.8, (34, 32, 34))                        # disc
    circ(d, cx, cy, rad * 0.80, None, (24, 22, 25), 1.1)
    # counterweight: segment of the disc beyond a chord, opposite the pin
    cwc = ang + math.pi
    r_arc, chord = rad * 0.89, rad * 0.58
    half = math.acos(chord / r_arc)
    pts = [(cx + math.cos(cwc + t) * r_arc, cy + math.sin(cwc + t) * r_arc)
           for t in [-half + 2 * half * k / 16 for k in range(17)]]
    poly(d, pts, (38, 36, 39), (22, 20, 23), 1.2)
    # holes: relative to the pin direction (phi = 0 is the pin)
    def at(phi, rr):
        a = ang + math.radians(phi)
        return cx + math.cos(a) * rad * rr, cy + math.sin(a) * rad * rr, a
    for phi in (-62, 62, -120, 120):
        x, y, a = at(phi, 0.58)
        ellipse_rot(d, x, y, 0.17 * rad, 0.095 * rad, a, (29, 27, 30), (14, 12, 15))
    for phi in (-90, 90):
        x, y, a = at(phi, 0.60)
        ellipse_rot(d, x, y, 0.115 * rad, 0.072 * rad, a, (28, 26, 29), (15, 13, 16))
        circ(d, x, y, 0.035 * rad, (40, 38, 41), (16, 14, 17), 0.8)
    for phi in (-30, 30, -152, 152, 180):
        x, y, a = at(phi, 0.64)
        circ(d, x, y, 0.07 * rad, (26, 24, 27), (14, 12, 15), 1.0)
    # keyhole web from the hub up to the crank pin boss
    r1, r2, dd = 0.29 * rad, 0.20 * rad, RC
    b = math.acos((r1 - r2) / dd)
    p2 = (cx + math.cos(ang) * dd, cy + math.sin(ang) * dd)
    web = []
    for s in (1, -1):
        n = ang + s * b
        web.append((cx + math.cos(n) * r1, cy + math.sin(n) * r1))
        web.append((p2[0] + math.cos(n) * r2, p2[1] + math.sin(n) * r2))
    poly(d, [web[0], web[1], web[3], web[2]], (28, 26, 29), (14, 12, 15), 1.1)
    circ(d, p2[0], p2[1], r2, (28, 26, 29), (14, 12, 15), 1.1)
    circ(d, cx, cy, r1, (28, 26, 29), (14, 12, 15), 1.2)
    circ(d, cx, cy, rad * 0.135, (84, 84, 90), (20, 18, 21), 1.2)
    circ(d, cx, cy, rad * 0.075, None, (66, 66, 72), 0.8)


def ellipse_rot(d, cx, cy, ra, rb, ang, fill, ol):
    # ellipse with its long axis (ra) along direction ang
    pts = []
    for i in range(22):
        t = 2 * math.pi * i / 22
        u, v = ra * math.cos(t), rb * math.sin(t) * (1.0 + 0.22 * math.cos(t))
        pts.append((cx + math.cos(ang) * u - math.sin(ang) * v, cy + math.sin(ang) * u + math.cos(ang) * v))
    poly(d, pts, fill, ol, 1.1)

def small_wheel(d, cx, cy, rad):
    small_tire(d, cx, cy, rad)

def rod(d, p0, p1, w, fill=STEEL):
    bar(d, p0, p1, STEEL_D, w + 2.6)
    bar(d, p0, p1, fill, w)
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    ln = max(math.hypot(dx, dy), 1e-6)
    nx, ny = -dy / ln, dx / ln
    if ny > 0:
        nx, ny = -nx, -ny
    off = w * 0.26
    line(d, (p0[0] + nx * off, p0[1] + ny * off), (p1[0] + nx * off, p1[1] + ny * off), STEEL_H, 0.9)


def tapered_rod(d, p0, p1, w0, w1):
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    ln = max(math.hypot(dx, dy), 1e-6)
    nx, ny = -dy / ln, dx / ln
    pts = [(p0[0] + nx * w0 / 2, p0[1] + ny * w0 / 2), (p1[0] + nx * w1 / 2, p1[1] + ny * w1 / 2),
           (p1[0] - nx * w1 / 2, p1[1] - ny * w1 / 2), (p0[0] - nx * w0 / 2, p0[1] - ny * w0 / 2)]
    poly(d, pts, STEEL, STEEL_D, 1.3)
    n = int(ln // 14)
    for i in range(1, n):
        t = i / n
        circ(d, p0[0] + dx * t, p0[1] + dy * t, 1.4, (52, 50, 56))

def tapered_rod(d, p0, p1, w0, w1):
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    ln = max(math.hypot(dx, dy), 1e-6)
    nx, ny = -dy / ln, dx / ln
    pts = [(p0[0] + nx * w0 / 2, p0[1] + ny * w0 / 2), (p1[0] + nx * w1 / 2, p1[1] + ny * w1 / 2),
           (p1[0] - nx * w1 / 2, p1[1] - ny * w1 / 2), (p0[0] - nx * w0 / 2, p0[1] - ny * w0 / 2)]
    poly(d, pts, STEEL, STEEL_D, 1.4)
    n = int(ln // 14)
    for i in range(1, n):
        t = i / n
        circ(d, p0[0] + dx * t, p0[1] + dy * t, 1.5, (56, 54, 60))

def engine(d, e, a):
    ax, x0, x1 = e["axles"], e["x0"], e["x1"]
    rod_end = x1 + 10
    pins = [(x + RC * math.cos(a), YC + RC * math.sin(a)) for x in ax]
    px, py = pins[1]
    xc = px - math.sqrt(L * L - (py - YC) ** 2)
    for dy in (-17, 17):
        line(d, (rod_end + 4, YC + dy), (rod_end + 96, YC + dy), (64, 62, 68), 5)
    line(d, (rod_end, YC), (xc - 12, YC), (130, 130, 138), 7)
    rod(d, pins[0], pins[3], 14.0)                                  # coupling rod
    for i in (1, 2):                                                # knuckle collars
        x, y = pins[i]
        rect(d, x - 11, y - 13, x + 11, y + 13, (100, 100, 108), r=5, ol=STEEL_D, ow=1.3)
    tapered_rod(d, (xc, YC), (px, py), 9.0, 18.0)                   # riveted main rod

    ae = a - math.pi / 2
    Pe = (ax[1] + 16 * math.cos(ae), YC + 16 * math.sin(ae))
    C0 = (ax[1] - 70, YC - 30)
    Q = circle_hit(Pe, 72.0, C0, 34.0)
    U = (2 * C0[0] - Q[0], 2 * C0[1] - Q[1])
    D = (C0[0] + 0.4 * (U[0] - C0[0]), C0[1] + 0.4 * (U[1] - C0[1]))
    Ky = YC - 38
    Kx = D[0] - math.sqrt(max(e["lr"] ** 2 - (Ky - D[1]) ** 2, 1.0))
    X = (xc, YC - 14)
    V = (2 * Kx - X[0], 2 * Ky - X[1])
    bar(d, (ax[1], YC), Pe, STEEL_D, 11)
    bar(d, (ax[1], YC), Pe, STEEL, 7)
    rod(d, Pe, Q, 6.0)
    rod(d, U, Q, 8.0)
    circ(d, C0[0], C0[1], 6, (40, 37, 40), (130, 130, 138), 1.4)
    rod(d, D, (Kx, Ky), 5.6)
    rod(d, X, V, 5.6)
    line(d, V, (x1 - 8, V[1]), (130, 130, 138), 4.5)
    circ(d, V[0], V[1], 4.5, (124, 124, 132), (30, 27, 29), 1.0)
    circ(d, Kx, Ky, 3.4, (124, 124, 132), (30, 27, 29), 1.0)

    rect(d, xc - 12, YC - 12, xc + 12, YC + 12, (40, 37, 40), r=4, ol=(124, 124, 132), ow=1.6)
    line(d, (xc - 8, YC), (xc + 8, YC), (76, 76, 84), 1.4)
    for i, (x, y) in enumerate(pins):
        hexboss(d, x, y, 12.0 if i == 1 else 10.0)

def draw_loco(layer, f, poses=None, fx=True):
    d = ImageDraw.Draw(layer)
    for x, r in SMALL:                        # rotating plate wheels sit under the truck frames
        small_wheel_dyn(d, x, YR - r, r, small_ang(f, r))
    layer.alpha_composite(TRUCKS)
    d = ImageDraw.Draw(layer)
    bogie_dynamic(d, f)
    dist = DIST_LOOP * f / N
    a = 0.5 - dist / R
    angs = poses or (a + ENG_F["phase"], a + ENG_R["phase"])
    for e, ang in zip((ENG_F, ENG_R), angs):
        for x in e["axles"]:
            wheel(d, x, YC, R, ang)
    layer.alpha_composite(OVER)
    d = ImageDraw.Draw(layer)
    for e, ang in zip((ENG_F, ENG_R), angs):
        engine(d, e, ang)
    if fx:                                    # v8: smoke and steam over everything
        layer.alpha_composite(fx_layer(f))

# ------------------------------------------------------------------ v8: steam and smoke
import random

_SOFT = None


def soft_sprite():
    """128 px radial falloff used for every puff blob (cached)."""
    global _SOFT
    if _SOFT is None:
        n = 128
        im = Image.new("L", (n, n))
        px = im.load()
        for y in range(n):
            for x in range(n):
                r2 = ((x + 0.5) / n * 2 - 1) ** 2 + ((y + 0.5) / n * 2 - 1) ** 2
                px[x, y] = int(255 * (max(0.0, 1.0 - r2) ** 0.75))
        _SOFT = im
    return _SOFT


def blob(layer, cx, cy, rad, col, alpha):
    """Soft circular puff, alpha-composited with clipping. Coordinates in reference px."""
    if alpha <= 0.004:
        return
    px, py = P(cx, cy)
    d = int(2 * rad * SC) + 2
    if d < 3:
        return
    mask = soft_sprite().resize((d, d), Image.BILINEAR).point(lambda v: int(v * min(1.0, alpha)))
    tile = Image.new("RGBA", (d, d), tuple(int(c) for c in col) + (255,))
    tile.putalpha(mask)
    x0, y0 = int(px - d / 2), int(py - d / 2)
    sx0, sy0 = max(0, -x0), max(0, -y0)
    ex, ey = min(d, layer.width - x0), min(d, layer.height - y0)
    if ex <= sx0 or ey <= sy0:
        return
    layer.alpha_composite(tile.crop((sx0, sy0, ex, ey)), (x0 + sx0, y0 + sy0))


def mix(c0, c1, t):
    t = max(0.0, min(1.0, t))
    return tuple(c0[i] + (c1[i] - c0[i]) * t for i in range(3))


def smoothstep(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


STACK = (395.0, 117.0)          # exhaust: top of the smokebox
BEATS = 16                      # 8 exhaust beats per driver turn, plus half-beat wisps for a continuous plume
SMOKE_LIFE = 0.9               # puff lifetime in loop fractions
CLUSTERS = {}


def puff_cluster(i):
    """Fixed random billow shape per puff so every loop repeats exactly."""
    if i not in CLUSTERS:
        rnd = random.Random(4014 + i * 17)
        CLUSTERS[i] = dict(
            blobs=[(rnd.uniform(0, 2 * math.pi), rnd.random() ** 0.6, rnd.uniform(0.34, 0.7),
                    rnd.uniform(0.6, 1.0)) for _ in range(16)],
            wind=rnd.uniform(0.92, 1.1), rise=rnd.uniform(0.9, 1.12),
            ph=rnd.uniform(0, 6.28), ph2=rnd.uniform(0, 6.28))
    return CLUSTERS[i]


def fx_smoke(layer, f):
    t = f / N
    puffs = []
    for i in range(BEATS):
        u = (t - i / BEATS) % 1.0
        if u < SMOKE_LIFE:
            puffs.append((u / SMOKE_LIFE, i))
    for s, i in sorted(puffs, reverse=True):                   # oldest (largest) first
        c = puff_cluster(i)
        x = STACK[0] + 1050 * (s ** 0.8) * c["wind"] + 16 * math.sin(c["ph"] + s * 5.0) * s
        y = STACK[1] - 6 - 250 * (1 - (1 - s) ** 2.1) * c["rise"] + 12 * math.sin(c["ph2"] + s * 4.0) * s
        rad = 10 + 70 * (s ** 0.6)
        alpha = 0.55 * (1 - smoothstep(s)) ** 0.9 * min(1.0, 0.35 + s * 9)
        base = mix((30, 28, 32), (150, 152, 162), s ** 0.75)
        items = []
        for ang, dist, rr, al in c["blobs"]:
            bx = x + math.cos(ang) * dist * rad * 0.72
            by = y + math.sin(ang) * dist * rad * 0.52
            items.append((by, bx, rad * rr, al))
        for by, bx, br, al in sorted(items, reverse=True):     # lowest first, lit tops last
            lit = -(by - y) / max(rad, 1.0)                    # >0 on top of the puff
            col = mix(base, (205, 208, 218), 0.20 * s + 0.16 * max(0.0, lit))
            col = mix(col, (14, 13, 16), 0.28 * max(0.0, -lit) * (1 - s))
            blob(layer, bx, by, br, col, alpha * al)


def fx_steam(layer, f):
    t = f / N
    white, shade = (244, 246, 250), (196, 203, 214)
    # ---- cylinder-cock blowdown: bursts at every cylinder, four per turn per engine
    for e, ph in ((ENG_F, 0.0), (ENG_R, 0.37)):
        for cx in (e["x0"] + 16, e["x1"] - 16):
            for b in range(4):
                u = (t - (b / 4.0 + ph * 0.25)) % 1.0
                life = 0.27
                if u > life:
                    continue
                s = u / life
                rnd = random.Random(int(cx) * 7 + b)
                for k in range(5):
                    dx, dy = rnd.uniform(-5, 5), rnd.uniform(-4, 4)
                    x = cx + dx + 150 * (s ** 0.8) * rnd.uniform(0.8, 1.25) + 6 * k * s
                    y = 402 + dy - 34 * (s ** 0.7) * rnd.uniform(0.7, 1.2) + 10 * math.sin(k + s * 6) * s
                    y = min(y, YR - 3)
                    rad = 8 + 30 * (s ** 0.55) * rnd.uniform(0.8, 1.2)
                    alpha = 0.6 * (1 - smoothstep(s)) * min(1.0, 0.4 + s * 8)
                    blob(layer, x, y + rad * 0.18, rad, shade, alpha * 0.55)
                    blob(layer, x, y, rad * 0.9, white, alpha)
    # ---- safety valves: three continuous plumes on top of the boiler
    for vx, vy, strength in ((872, 111, 1.0), (894, 111, 0.9), (916, 112, 1.1)):
        for i in range(22):
            s = (t * 1.0 + i / 22.0 + vx * 0.013) % 1.0
            wob = math.sin(2 * math.pi * (s * 2 + vx * 0.01)) * 7 * s
            x = vx + 210 * (s ** 1.25) * strength + wob
            y = vy - 6 - 150 * (1 - (1 - s) ** 1.8) * strength
            rad = 7 + 26 * (s ** 0.8)
            alpha = 0.5 * (1 - smoothstep(s)) ** 1.1 * min(1.0, s * 7 + 0.2)
            blob(layer, x, y + rad * 0.15, rad, shade, alpha * 0.45)
            blob(layer, x, y, rad * 0.88, white, alpha)
    # ---- whistle/auxiliary leak: thin wisp from the air pump on the front deck
    for i in range(6):
        s = (t * 2 + i / 6.0) % 1.0                              # two cycles per loop
        x = 236 + 60 * s * s + 4 * math.sin(2 * math.pi * s * 2)
        y = 258 - 40 * s
        blob(layer, x, y, 3 + 11 * s, white, 0.55 * (1 - smoothstep(s)) * min(1.0, s * 8 + 0.2))


def fx_layer(f):
    lay = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    fx_smoke(lay, f)
    fx_steam(lay, f)
    return lay


def make_sky():
    """Soft winter-sky gradient + ballast, so white steam stays readable."""
    img = Image.new("RGBA", (CW, CH))
    d = ImageDraw.Draw(img)
    ground = int(P(0, YR)[1])
    top, hor = (112, 142, 182), (222, 232, 242)
    for y in range(CH):
        if y < ground:
            k = (y / max(1, ground)) ** 1.1
            c = tuple(int(top[i] + (hor[i] - top[i]) * k) for i in range(3))
        else:
            k = (y - ground) / max(1, CH - ground)
            c = tuple(int(a + (b - a) * k) for a, b in zip((196, 200, 208), (150, 152, 160)))
        d.line([(0, y), (CW, y)], fill=c + (255,))
    d.line([(0, ground), (CW, ground)], fill=(40, 40, 46, 255), width=max(2, int(SC * 2)))
    return img


# ------------------------------------------------------------------ render
def build():
    global BODY, OVER, TRUCKS
    BODY, OVER, TRUCKS = make_body(), make_over(), make_trucks()


def render_gif(fw=2000):
    t0 = time.time()
    setup(fw)
    build()
    white = make_sky()
    frames = []
    for f in range(N):
        layer = BODY.copy()
        draw_loco(layer, f)
        fr = white.copy()
        fr.alpha_composite(layer)
        frames.append(fr.resize((FW, FH), Image.LANCZOS).convert("RGB"))
    print(f"rendered {N} frames in {time.time() - t0:.1f}s")
    montage = Image.new("RGB", (FW * 2, FH * 2))
    for i, k in enumerate((0, 15, 30, 45)):
        montage.paste(frames[k], ((i % 2) * FW, (i // 2) * FH))
    pal = montage.quantize(colors=250, method=Image.MEDIANCUT, dither=0)
    pf = [fr.quantize(palette=pal, dither=0) for fr in frames]
    gif = os.path.join(HERE, "bigboy_v8.gif")
    pf[0].save(gif, save_all=True, append_images=pf[1:], duration=1000 // FPS,
               loop=0, optimize=False, disposal=1)
    print("gif: %.1f MB" % (os.path.getsize(gif) / 1e6))


def render_still_and_sprite(scale=1.6, pose=(-1.55, -0.12)):
    # high-resolution still in the same pose as the close-up references
    setup(int(CWR * scale))
    build()
    layer = BODY.copy()
    draw_loco(layer, 14, poses=pose)
    sky = make_sky()
    sky.alpha_composite(layer)
    still = sky.resize((FW, FH), Image.LANCZOS).convert("RGB")
    clean = BODY.copy()
    draw_loco(clean, 0, poses=pose, fx=False)               # sprite: locomotive only
    small = clean.resize((FW, FH), Image.LANCZOS)
    still.save(os.path.join(HERE, "bigboy_v8.png"))
    small.crop(small.getbbox()).save(os.path.join(HERE, "bigboy_v8_sprite.png"))
    # close-up of the wheel section: rear drivers + trailing truck, and the tender trucks
    def crop(xa, xb, ya=262, yb=430):
        return still.crop((int((xa - X0) * K), int((ya - Y0) * K), int((xb - X0) * K), int((yb - Y0) * K)))
    a, b = crop(60, 840), crop(780, 1700)
    gap = int(12 * K)
    sheet = Image.new("RGB", (max(a.width, b.width), a.height + b.height + gap), (255, 255, 255))
    sheet.paste(a, (0, 0))
    sheet.paste(b, (0, a.height + gap))
    sheet.save(os.path.join(HERE, "bigboy_v8_wheels.png"))

if __name__ == "__main__":
    render_gif()
    render_still_and_sprite()
