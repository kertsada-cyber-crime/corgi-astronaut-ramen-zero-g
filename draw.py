#!/usr/bin/env python3
"""Draw 'Slurp in Orbit' — corgi astronaut slurping ramen in zero gravity.

Procedural flat illustration, cel-shaded, thick outlines. Fully deterministic:
no randomness, no time. Drawn at 2x and downscaled for smooth edges.
"""
import math
from PIL import Image, ImageDraw, ImageFont

S = 2                      # supersample factor
W = H = 1024 * S
OUT = "entry.png"

# Palette
CREAM = (250, 238, 214)
CREAM_D = (238, 220, 188)
WALL = (246, 231, 203)
PANEL = (232, 210, 172)
INK = (58, 38, 28)
ORANGE = (232, 138, 58)    # corgi fur
ORANGE_D = (205, 112, 40)
CREAM_FUR = (252, 236, 205)
WHITE = (255, 255, 255)
SUIT = (248, 248, 244)
SUIT_SH = (214, 220, 226)
RED = (214, 69, 55)
RED_D = (178, 48, 38)
YELLOW = (250, 196, 70)    # noodles
YELLOW_D = (232, 164, 40)
BLUE = (52, 120, 205)      # earth ocean
BLUE_D = (34, 92, 175)
GREEN = (96, 178, 92)
GREEN_D = (70, 150, 72)
PINK = (245, 150, 150)
TONGUE = (238, 110, 130)
BROWN = (146, 96, 52)      # chopsticks
CHOP_D = (110, 70, 36)
ONION = (110, 190, 90)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(size):
    return ImageFont.truetype(FONT_BOLD, int(size * S))


def ell(d, box, fill=None, outline=None, width=1):
    d.ellipse([v * S for v in box], fill=fill,
              outline=outline, width=int(width * S))


def poly(d, pts, fill=None, outline=None, width=1):
    d.polygon([(x * S, y * S) for x, y in pts], fill=fill,
              outline=outline)
    if outline:
        d.line([(x * S, y * S) for x, y in pts] + [(pts[0][0] * S, pts[0][1] * S)],
               fill=outline, width=int(width * S), joint="curve")


def rrect(d, box, r, fill=None, outline=None, width=1):
    d.rounded_rectangle([v * S for v in box], radius=int(r * S), fill=fill,
                        outline=outline, width=int(width * S))


def line(d, pts, fill, width=1):
    d.line([(x * S, y * S) for x, y in pts], fill=fill,
           width=int(width * S), joint="curve")


def arc(d, box, a0, a1, fill, width=1):
    d.arc([v * S for v in box], a0, a1, fill=fill, width=int(width * S))


def wavy(d, x0, y0, x1, y1, amp, waves, fill, width):
    """Sine-wave polyline from (x0,y0) to (x1,y1)."""
    pts = []
    n = 60
    for i in range(n + 1):
        t = i / n
        x = x0 + (x1 - x0) * t
        y = y0 + (y1 - y0) * t
        # perpendicular offset
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy) or 1
        px, py = -dy / L, dx / L
        off = amp * math.sin(t * waves * 2 * math.pi)
        pts.append((x + px * off, y + py * off))
    line(d, pts, fill, width)


def star4(d, cx, cy, r, fill):
    poly(d, [(cx, cy - r), (cx + r * 0.28, cy - r * 0.28), (cx + r, cy),
             (cx + r * 0.28, cy + r * 0.28), (cx, cy + r),
             (cx - r * 0.28, cy + r * 0.28), (cx - r, cy),
             (cx - r * 0.28, cy - r * 0.28)], fill=fill)


def draw():
    img = Image.new("RGB", (W, H), WALL)
    d = ImageDraw.Draw(img)

    # ---- wall panels ----
    for x in (0, 1024):
        pass
    # side wall strips
    d.rectangle([0, 0, 60 * S, H], fill=CREAM_D)
    d.rectangle([964 * S, 0, W, H], fill=CREAM_D)
    # panel seams
    for y in (180, 830):
        line(d, [(60, y), (964, y)], PANEL, 4)
    for x in (60, 964):
        line(d, [(x, 0), (x, 1024)], PANEL, 4)
    # rivets
    for (rx, ry) in [(90, 90), (934, 90), (90, 934), (934, 934),
                     (90, 512), (934, 512)]:
        ell(d, (rx - 7, ry - 7, rx + 7, ry + 7), fill=PANEL, outline=INK, width=2)

    # ---- big round window, right ----
    wx, wy, wr = 745, 430, 305
    # window frame shadow + frame
    ell(d, (wx - wr - 14, wy - wr - 14, wx + wr + 14, wy + wr + 14),
        fill=(120, 96, 70))
    ell(d, (wx - wr, wy - wr, wx + wr, wy + wr), fill=(24, 30, 52),
        outline=INK, width=10)
    # clip earth to window circle via mask
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([(wx - wr + 8) * S, (wy - wr + 8) * S,
                (wx + wr - 8) * S, (wy + wr - 8) * S], fill=255)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    # space inside window
    ld.ellipse([(wx - wr + 8) * S, (wy - wr + 8) * S,
                (wx + wr - 8) * S, (wy + wr - 8) * S], fill=(16, 22, 46, 255))
    # Earth: big circle, mostly filling window, offset down-left
    ex, ey, er = 700, 520, 330
    ld.ellipse([(ex - er) * S, (ey - er) * S, (ex + er) * S, (ey + er) * S],
               fill=BLUE + (255,))
    # night shading on earth (left/bottom darker)
    ld.ellipse([(ex - er - 60) * S, (ey - er + 40) * S,
                (ex + er - 130) * S, (ey + er + 60) * S], fill=BLUE_D + (255,))
    # continents (green blobs)
    for (cx, cy, rx, ry, rot) in [
            (600, 380, 95, 60, -20), (690, 330, 60, 42, 10),
            (790, 470, 80, 55, -15), (620, 560, 70, 45, 25),
            (840, 330, 45, 30, 0), (560, 460, 40, 28, 15)]:
        blob = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        bd = ImageDraw.Draw(blob)
        bd.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S],
                   fill=GREEN + (255,))
        blob = blob.rotate(rot, center=(cx * S, cy * S))
        layer.alpha_composite(blob)
    # irregular continent edges: satellite blobs around the main ones
    for (cx, cy, rx, ry) in [(540, 400, 45, 30), (660, 350, 40, 26),
                             (760, 440, 42, 28), (850, 480, 36, 24),
                             (580, 590, 38, 24), (700, 300, 30, 20)]:
        ld.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S],
                   fill=GREEN + (255,))
    for (cx, cy, rx, ry) in [(640, 400, 45, 28), (800, 490, 38, 24),
                             (600, 580, 32, 20)]:
        ld.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S],
                   fill=GREEN_D + (255,))
    # clouds: small soft white wisps
    for (cx, cy, rx, ry) in [(620, 350, 55, 9), (700, 420, 65, 10),
                             (780, 300, 50, 8), (660, 520, 60, 9),
                             (820, 420, 45, 8), (560, 470, 38, 7),
                             (740, 380, 40, 7), (640, 300, 42, 7)]:
        ld.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S],
                   fill=(255, 255, 255, 220))
    # atmosphere rim (bright arc on earth edge, upper right)
    ld.arc([(ex - er) * S, (ey - er) * S, (ex + er) * S, (ey + er) * S],
           start=300, end=60, fill=(150, 210, 255, 255), width=int(10 * S))
    # stars inside window
    for (sx, sy, sr) in [(560, 220, 7), (900, 200, 6), (950, 320, 5),
                         (520, 300, 5), (880, 620, 6), (600, 180, 5)]:
        star4(ld, sx, sy, sr, (255, 255, 255, 255))
    img.paste(Image.composite(layer, Image.new("RGBA", (W, H), (0, 0, 0, 0)), mask),
              (0, 0), mask)
    # window glass highlight
    arc(d, (wx - wr + 40, wy - wr + 30, wx + wr - 90, wy + wr - 120),
        200, 320, (255, 255, 255), 10)
    # frame bolts
    for ang in range(0, 360, 45):
        bx = wx + (wr + 2) * math.cos(math.radians(ang))
        by = wy + (wr + 2) * math.sin(math.radians(ang))
        ell(d, (bx - 6, by - 6, bx + 6, by + 6), fill=(200, 180, 140),
            outline=INK, width=2)

    # ---- stars on wall (left, small) ----
    for (sx, sy, sr) in [(120, 250, 8), (170, 140, 6), (110, 700, 6),
                         (210, 850, 7), (150, 420, 5)]:
        star4(d, sx, sy, sr, (240, 200, 110))

    # ---- corgi layer (drawn upright, then rotated -12 deg) ----
    cl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cd = ImageDraw.Draw(cl)
    # tail (small, wagging up behind body)
    poly(cd, [(600, 470), (640, 420), (668, 448), (640, 492)],
         fill=CREAM_FUR, outline=INK, width=5)
    ell(cd, (636, 418, 668, 448), fill=CREAM_FUR, outline=INK, width=5)
    # back legs (short, dangling, white suit boots)
    for (lx, ly) in [(560, 640), (610, 655)]:
        rrect(cd, (lx - 26, ly - 10, lx + 26, ly + 78), 22,
              fill=SUIT, outline=INK, width=5)
        ell(cd, (lx - 30, ly + 52, lx + 30, ly + 92), fill=ORANGE,
            outline=INK, width=5)
    # body: long horizontal ellipse, white suit
    ell(cd, (300, 470, 640, 660), fill=SUIT, outline=INK, width=7)
    # suit shading + orange back patch
    ell(cd, (430, 470, 640, 560), fill=ORANGE, outline=INK, width=5)
    # belly shading
    arc(cd, (330, 560, 560, 700), 0, 180, SUIT_SH, 8)
    # suit details: chest panel + buttons + mission patch
    ell(cd, (330, 500, 430, 600), fill=CREAM_FUR, outline=INK, width=4)
    ell(cd, (520, 540, 556, 576), fill=RED, outline=INK, width=4)
    star4(cd, 538, 558, 10, WHITE)
    for by in (520, 560, 600):
        ell(cd, (455 - 5, by - 5, 455 + 5, by + 5), fill=SUIT_SH,
            outline=INK, width=3)
    # front legs reaching forward-down (holding chopsticks)
    # far front leg
    rrect(cd, (330, 600, 372, 700), 18, fill=SUIT, outline=INK, width=5)
    ell(cd, (324, 676, 378, 716), fill=ORANGE, outline=INK, width=5)
    # near front leg (reaching toward cup)
    poly(cd, [(300, 590), (352, 585), (380, 690), (330, 700)],
         fill=SUIT, outline=INK, width=5)
    ell(cd, (318, 678, 378, 722), fill=ORANGE, outline=INK, width=5)

    # ---- head ----
    hx, hy = 330, 400          # head centre
    # ears: tall triangles
    poly(cd, [(hx - 118, hy - 60), (hx - 138, hy - 175), (hx - 52, hy - 105)],
         fill=ORANGE, outline=INK, width=6)
    poly(cd, [(hx - 100, hy - 78), (hx - 112, hy - 140), (hx - 66, hy - 100)],
         fill=PINK)
    poly(cd, [(hx + 52, hy - 105), (hx + 138, hy - 175), (hx + 118, hy - 60)],
         fill=ORANGE, outline=INK, width=6)
    poly(cd, [(hx + 66, hy - 100), (hx + 112, hy - 140), (hx + 100, hy - 78)],
         fill=PINK)
    # head: wide corgi face
    ell(cd, (hx - 150, hy - 105, hx + 150, hy + 125), fill=ORANGE,
        outline=INK, width=7)
    # white muzzle / cheeks
    ell(cd, (hx - 118, hy + 10, hx + 118, hy + 125), fill=CREAM_FUR,
        outline=INK, width=5)
    # forehead blaze
    poly(cd, [(hx - 34, hy - 100), (hx + 34, hy - 100), (hx + 14, hy - 30),
              (hx, hy - 52), (hx - 14, hy - 30)], fill=CREAM_FUR)
    # happy closed eyes ^^
    arc(cd, (hx - 118, hy - 42, hx - 48, hy + 18), 200, 340, INK, 9)
    arc(cd, (hx + 48, hy - 42, hx + 118, hy + 18), 200, 340, INK, 9)
    # blush
    ell(cd, (hx - 138, hy + 38, hx - 92, hy + 66), fill=PINK)
    ell(cd, (hx + 92, hy + 38, hx + 138, hy + 66), fill=PINK)
    # nose
    ell(cd, (hx - 26, hy + 28, hx + 26, hy + 58), fill=INK)
    ell(cd, (hx - 12, hy + 32, hx + 2, hy + 44), fill=(120, 90, 80))
    # open slurping mouth + tongue
    ell(cd, (hx - 52, hy + 62, hx + 52, hy + 122), fill=(120, 40, 40),
        outline=INK, width=5)
    ell(cd, (hx - 30, hy + 82, hx + 30, hy + 122), fill=TONGUE,
        outline=INK, width=4)
    line(cd, [(hx, hy + 92), (hx, hy + 112)], INK, 4)

    # ---- helmet bubble (transparent, over head) ----
    helm = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    hd = ImageDraw.Draw(helm)
    hd.ellipse([(hx - 195) * S, (hy - 195) * S, (hx + 195) * S, (hy + 195) * S],
               fill=(170, 215, 245, 38),
               outline=(255, 255, 255, 230), width=int(7 * S))
    hd.ellipse([(hx - 185) * S, (hy - 185) * S, (hx + 185) * S, (hy + 185) * S],
               outline=(90, 140, 190, 160), width=int(3 * S))
    # glass highlights
    hd.arc([(hx - 165) * S, (hy - 165) * S, (hx + 40) * S, (hy + 40) * S],
           start=150, end=260, fill=(255, 255, 255, 220), width=int(12 * S))
    hd.ellipse([(hx + 95) * S, (hy - 150) * S, (hx + 135) * S, (hy - 110) * S],
               fill=(255, 255, 255, 200))
    # helmet ring: thin arc under the chin only (never covers the face)
    hd.arc([(hx - 135) * S, (hy + 95) * S, (hx + 135) * S, (hy + 175) * S],
           start=15, end=165, fill=(200, 210, 220, 255), width=int(10 * S))
    hd.arc([(hx - 135) * S, (hy + 95) * S, (hx + 135) * S, (hy + 175) * S],
           start=15, end=165, fill=(58, 38, 28, 255), width=int(3 * S))
    cl.alpha_composite(helm)
    # noodle stuck on helmet glass (tiny yellow squiggle, upper right of helmet)
    wavy(cd, hx + 118, hy - 118, hx + 168, hy - 78, 7, 2, YELLOW_D, 7)

    # rotate corgi layer -12 deg around its centre and paste
    cl = cl.rotate(-12, resample=Image.BICUBIC, center=(470 * S, 520 * S))
    img.paste(cl, (0, 0), cl)

    # ---- noodle strand: mouth -> cup (long, wavy, yellow) ----
    # mouth after rotation approx (400, 560); cup at (430, 830)
    wavy(d, 402, 566, 428, 780, 16, 3, YELLOW_D, 10)
    wavy(d, 402, 566, 428, 780, 16, 3, YELLOW, 6)

    # ---- chopsticks in front paw ----
    # two brown sticks from paw (approx 380, 700) up to mouth area
    line(d, [(352, 700), (428, 560)], BROWN, 9)
    line(d, [(372, 706), (448, 566)], CHOP_D, 9)
    line(d, [(352, 700), (428, 560)], (190, 130, 80), 3)
    # floating loose chopstick (in the cabin air, upper-left of the window)
    line(d, [(470, 140), (550, 210)], BROWN, 9)
    line(d, [(470, 140), (550, 210)], (190, 130, 80), 3)

    # ---- ramen cup below corgi ----
    cx0, cy0 = 430, 800
    # steam curls
    wavy(d, 380, 780, 360, 700, 14, 2, (255, 255, 255), 7)
    wavy(d, 470, 780, 492, 706, 14, 2, (255, 255, 255), 7)
    wavy(d, 425, 782, 425, 716, 10, 2, (255, 255, 255), 7)
    # noodles mound on top of cup
    for (nx, ny, nr) in [(390, 792, 26), (430, 784, 30), (472, 792, 26)]:
        ell(d, (nx - nr, ny - nr + 8, nx + nr, ny + nr - 6), fill=YELLOW,
            outline=YELLOW_D, width=4)
    wavy(d, 372, 790, 488, 790, 8, 4, YELLOW_D, 5)
    # cup body (trapezoid, slightly tilted)
    poly(d, [(352, 806), (508, 806), (488, 950), (372, 950)],
         fill=RED, outline=INK, width=6)
    # white label band
    poly(d, [(360, 838), (500, 838), (494, 908), (366, 908)],
         fill=WHITE, outline=INK, width=4)
    # label text RAMEN
    f_ramen = font(34)
    d.text((430 * S, 872 * S), "RAMEN", font=f_ramen, fill=RED_D, anchor="mm")
    # cup rim
    ell(d, (346, 792, 514, 822), fill=(245, 245, 240), outline=INK, width=5)
    ell(d, (360, 796, 500, 814), fill=YELLOW, outline=YELLOW_D, width=3)

    # ---- floating broth drops + green onion bits ----
    for (bx, by, br) in [(560, 700, 12), (590, 640, 9), (300, 700, 10),
                         (520, 760, 8), (640, 560, 9)]:
        ell(d, (bx - br, by - br, bx + br, by + br), fill=(240, 150, 60),
            outline=INK, width=3)
        ell(d, (bx - br + 3, by - br + 3, bx - br + 8, by - br + 8),
            fill=(255, 220, 150))
    for (ox, oy) in [(540, 600), (330, 760), (600, 740), (250, 620)]:
        rrect(d, (ox - 12, oy - 5, ox + 12, oy + 5), 5, fill=ONION,
              outline=INK, width=3)

    # ---- "SLURP!" speech bubble near mouth ----
    bx0, by0, bx1, by1 = 540, 460, 800, 560
    # tail
    poly(d, [(600, 545), (560, 600), (650, 555)], fill=WHITE,
         outline=INK, width=5)
    rrect(d, (bx0, by0, bx1, by1), 34, fill=WHITE, outline=INK, width=6)
    f_slurp = font(44)
    d.text((670 * S, 510 * S), "SLURP!", font=f_slurp, fill=RED_D, anchor="mm")

    # ---- soft light from window (right side brighter) ----
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([(500) * S, (-100) * S, (1150) * S, (950) * S],
               fill=(255, 240, 190, 28))
    img.paste(glow, (0, 0), glow)

    img = img.resize((1024, 1024), Image.LANCZOS)
    img.save(OUT, optimize=True)
    print("saved", OUT)


if __name__ == "__main__":
    draw()
