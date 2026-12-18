#!/usr/bin/env python3
"""Friendly Robot Baking Bread: Proudly Beaming Under a Lopsided Sourdough Loaf.

One-gag concept selection (see build-log.md for the full candidate list):
ten stagings were sketched; the winner is the single instantly readable
idea -- a tiny flour-dusted kitchen robot hoisting a sourdough loaf far
bigger than itself overhead like a trophy, while the loaf's right side
sags and droops toward its ear and the robot beams, oblivious and proud.
Big silhouette, big face, no text, no clutter: the joke (proud robot,
sagging loaf) must land in one second at thumbnail size.

Drawn procedurally with Pillow at 3x supersampling, downscaled to the
1024x1024 gate size. Writes $MAKEFUN_OUTPUT_DIR/entry.png (default
/output/entry.png) and refuses to leave an invalid image behind.
"""

import math
import os
import sys

from PIL import Image, ImageDraw

SIZE = 1024
SS = 3  # supersampling factor
MAX_BYTES = 1_048_576

INK = (35, 64, 74)          # deep teal outline
CREAM = (255, 243, 214)
PEACH = (255, 201, 143)
MINT = (127, 209, 192)
MINT_DARK = (64, 160, 150)
TEAL = (38, 128, 133)
ORANGE = (244, 140, 66)
PINK = (248, 140, 140)
CRUST = (214, 138, 62)
CRUST_DARK = (176, 98, 40)
CRUST_LIGHT = (240, 178, 96)
FLOUR = (255, 252, 244)


def S(v):
    return int(round(v * SS))


def box(x0, y0, x1, y1):
    return [S(x0), S(y0), S(x1), S(y1)]


def pts(points):
    return [(S(x), S(y)) for x, y in points]


def spline(points, closed=True, steps=14):
    """Catmull-Rom spline through points, for soft loaf/body silhouettes."""
    p = list(points)
    if closed:
        ext = [p[-1]] + p + [p[0], p[1]]
    else:
        ext = [p[0]] + p + [p[-1]]
    out = []
    for i in range(len(ext) - 3):
        p0, p1, p2, p3 = ext[i], ext[i + 1], ext[i + 2], ext[i + 3]
        for j in range(steps):
            t = j / steps
            t2, t3 = t * t, t * t * t
            out.append(tuple(
                0.5 * ((2 * p1[k]) + (-p0[k] + p2[k]) * t
                       + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t2
                       + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t3)
                for k in (0, 1)))
    if closed:
        out.append(out[0])
    return out


def thick_line(d, points, fill, width):
    d.line(pts(points), fill=fill, width=S(width), joint="curve")
    for x, y in (points[0], points[-1]):
        r = width / 2
        d.ellipse(box(x - r, y - r, x + r, y + r), fill=fill)


def soft_ellipse(img, cx, cy, rx, ry, color, alpha):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse(box(cx - rx, cy - ry, cx + rx, cy + ry), fill=color + (alpha,))
    img.alpha_composite(layer)


def draw():
    img = Image.new("RGBA", (SIZE * SS, SIZE * SS), CREAM + (255,))
    d = ImageDraw.Draw(img, "RGBA")

    # Warm kitchen backdrop: vertical gradient + one big arch of light.
    top, bottom = (255, 246, 220), (255, 216, 164)
    for y in range(SIZE * SS):
        t = y / (SIZE * SS)
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        d.line([(0, y), (SIZE * SS, y)], fill=c + (255,))
    d.ellipse(box(82, 40, 942, 900), fill=PEACH + (110,))
    d.ellipse(box(152, 105, 872, 825), fill=(255, 226, 178, 120))
    # Floor line and soft shadow.
    d.ellipse(box(212, 905, 812, 972), fill=(214, 150, 84, 90))

    # A few flour motes drifting in the light.
    for x, y, r in [(150, 180, 7), (905, 150, 9), (860, 560, 7), (140, 540, 8),
                    (210, 760, 6), (830, 760, 6), (770, 90, 6), (250, 90, 6)]:
        d.ellipse(box(x - r, y - r, x + r, y + r), fill=FLOUR + (190,))

    # Steam curls rising off the loaf.
    for cx, cy, flip in [(330, 92, 1), (520, 66, -1), (700, 108, 1)]:
        curl = [(cx + flip * 15 * math.sin(t / 13.0), cy + 34 - t)
                for t in range(0, 72, 6)]
        thick_line(d, curl, (255, 255, 255, 200), 15)

    # --- Arms first (behind loaf and body): long, straining, elbows out. ---
    arm_l = [(392, 778), (268, 648), (318, 452)]
    arm_r = [(632, 778), (768, 656), (706, 462)]
    for arm in (arm_l, arm_r):
        thick_line(d, arm, INK, 64)
        thick_line(d, arm, MINT, 46)
        ex, ey = arm[1]
        d.ellipse(box(ex - 34, ey - 34, ex + 34, ey + 34),
                  fill=MINT_DARK, outline=INK, width=S(7))

    # --- The lopsided loaf: tall proud dome on the left, right side
    # sagging and drooping down toward the robot's ear. ---
    loaf = [(196, 428), (152, 310), (206, 196), (326, 118), (478, 100),
            (636, 148), (788, 242), (872, 362), (880, 486), (800, 548),
            (712, 500), (640, 430), (500, 446), (352, 452), (252, 452)]
    loaf_pts = spline(loaf)
    d.polygon(pts(loaf_pts), fill=CRUST, outline=INK, width=S(11))
    # Darker baked underside band.
    under = [(196, 428), (252, 452), (352, 452), (500, 446), (640, 424),
             (712, 500), (800, 548), (792, 462), (700, 410), (520, 398),
             (340, 404), (228, 392)]
    d.polygon(pts(spline(under)), fill=CRUST_DARK + (150,))
    # Golden highlight on the proud dome.
    soft_ellipse(img, 392, 222, 210, 92, CRUST_LIGHT, 150)
    soft_ellipse(img, 330, 196, 120, 52, (255, 214, 140), 150)
    d = ImageDraw.Draw(img, "RGBA")
    # Scoring slashes: three neat ones on the dome, one sliding down the sag.
    thick_line(d, [(268, 286), (420, 208), (584, 196)], (255, 232, 190), 15)
    for x, y in [(322, 258), (398, 228), (474, 210), (542, 202)]:
        thick_line(d, [(x, y), (x + 34, y - 34)], (255, 232, 190), 13)
        thick_line(d, [(x, y), (x + 40, y + 22)], (255, 232, 190), 13)
    thick_line(d, [(700, 322), (772, 404)], (255, 232, 190), 15)
    # Fold crease where the sag gives up.
    thick_line(d, [(684, 296), (746, 400), (758, 500)], CRUST_DARK, 10)
    # Flour dust settled on top of the crust.
    for cx, cy, rx, ry in [(360, 150, 130, 30), (560, 150, 96, 24),
                           (238, 250, 60, 22), (824, 452, 44, 20)]:
        soft_ellipse(img, cx, cy, rx, ry, FLOUR, 170)
    d = ImageDraw.Draw(img, "RGBA")

    # Mitten hands gripping the loaf from underneath, flour on the knuckles.
    for hx, hy in [(318, 462), (706, 486)]:
        d.ellipse(box(hx - 52, hy - 44, hx + 52, hy + 48),
                  fill=(255, 226, 178), outline=INK, width=S(8))
        for fx in (-28, 0, 28):
            d.line(pts([(hx + fx, hy - 40), (hx + fx, hy - 12)]),
                   fill=INK, width=S(6))
        soft_ellipse(img, hx, hy + 18, 38, 20, FLOUR, 200)
    d = ImageDraw.Draw(img, "RGBA")

    # --- Legs and shoes: one foot planted, one tiptoe with effort. ---
    thick_line(d, [(452, 872), (438, 932)], INK, 52)
    thick_line(d, [(452, 872), (438, 932)], MINT_DARK, 36)
    thick_line(d, [(574, 872), (622, 918)], INK, 52)
    thick_line(d, [(574, 872), (622, 918)], MINT_DARK, 36)
    d.rounded_rectangle(box(372, 922, 492, 968), radius=S(22),
                        fill=ORANGE, outline=INK, width=S(8))
    d.polygon(pts(spline([(586, 900), (660, 902), (692, 946), (640, 964),
                          (592, 944)])), fill=ORANGE, outline=INK, width=S(8))
    # Flour puddles and a skid mark from the planted foot.
    for cx, cy, rx, ry in [(408, 970, 62, 13), (656, 966, 52, 12),
                           (316, 952, 38, 10)]:
        soft_ellipse(img, cx, cy, rx, ry, FLOUR, 215)
    d = ImageDraw.Draw(img, "RGBA")

    # --- Body with a cream apron. ---
    body = [(392, 742), (632, 742), (664, 862), (622, 906), (402, 906),
            (360, 862)]
    d.polygon(pts(spline(body)), fill=TEAL, outline=INK, width=S(10))
    apron = [(448, 756), (576, 756), (600, 884), (424, 884)]
    d.polygon(pts(spline(apron)), fill=(255, 248, 232), outline=INK, width=S(7))
    # Red heart stitched on the apron.
    heart = [(512, 872), (484, 842), (488, 822), (512, 836), (536, 822),
             (540, 842)]
    d.polygon(pts(spline(heart)), fill=(232, 84, 84), outline=INK, width=S(5))
    for bx, by in [(512, 782), (512, 806)]:
        d.ellipse(box(bx - 9, by - 9, bx + 9, by + 9), fill=INK)

    # --- Head: big, mint, beaming; flour dusted; eyes up at the loaf. ---
    for ex in (330, 694):  # ear caps
        d.ellipse(box(ex - 40, 596, ex + 40, 676), fill=ORANGE,
                  outline=INK, width=S(8))
        d.ellipse(box(ex - 17, 619, ex + 17, 653), fill=(255, 196, 120),
                  outline=INK, width=S(5))
    d.rounded_rectangle(box(342, 482, 682, 758), radius=S(96),
                        fill=MINT, outline=INK, width=S(11))
    d.rounded_rectangle(box(374, 514, 650, 726), radius=S(74),
                        fill=(255, 250, 238), outline=INK, width=S(7))
    # Flour smudges on forehead and cheek.
    soft_ellipse(img, 452, 540, 74, 26, FLOUR, 225)
    soft_ellipse(img, 612, 676, 46, 24, FLOUR, 210)
    d = ImageDraw.Draw(img, "RGBA")
    # Raised proud eyebrows.
    d.arc(box(414, 548, 494, 606), start=200, end=335, fill=INK, width=S(11))
    d.arc(box(530, 548, 610, 606), start=205, end=340, fill=INK, width=S(11))
    # Big eyes, pupils rolled up toward the loaf it cannot see sagging.
    for cx in (454, 570):
        d.ellipse(box(cx - 37, 576, cx + 37, 660), fill=(255, 255, 255),
                  outline=INK, width=S(7))
        d.ellipse(box(cx - 20, 574, cx + 20, 618), fill=INK)
        d.ellipse(box(cx - 8, 580, cx + 8, 596), fill=(255, 255, 255))
    # Rosy cheeks.
    soft_ellipse(img, 416, 664, 40, 26, PINK, 200)
    soft_ellipse(img, 608, 664, 40, 26, PINK, 200)
    d = ImageDraw.Draw(img, "RGBA")
    # Wide open proud smile with tongue.
    d.pieslice(box(456, 626, 568, 734), start=8, end=172, fill=(122, 52, 52),
               outline=INK, width=S(8))
    d.pieslice(box(484, 664, 540, 722), start=0, end=180, fill=(248, 140, 140))
    d.arc(box(456, 626, 568, 734), start=8, end=172, fill=INK, width=S(8))
    # Flour handprint on the head's top corner.
    soft_ellipse(img, 646, 522, 34, 22, FLOUR, 230)
    d = ImageDraw.Draw(img, "RGBA")

    # Dust puffs still settling around the feet.
    for cx, cy, r in [(330, 916, 30), (368, 892, 22), (700, 910, 28),
                      (664, 884, 20)]:
        soft_ellipse(img, cx, cy, r, r * 0.72, FLOUR, 190)

    return img.convert("RGB").resize((SIZE, SIZE), Image.LANCZOS)


def validate(path):
    """Gate guard: whole PNG, exactly 1024x1024, at most 1 MiB."""
    with Image.open(path) as im:
        im.verify()
    with Image.open(path) as im:
        if im.format != "PNG" or im.size != (SIZE, SIZE):
            raise ValueError(f"gate: format={im.format} size={im.size}")
    n = os.path.getsize(path)
    if n > MAX_BYTES:
        raise ValueError(f"gate: {n} bytes > {MAX_BYTES}")
    return n


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    draw().save(path, format="PNG", optimize=True)
    try:
        n = validate(path)
    except Exception as exc:  # never leave an invalid entry behind
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {path} ({SIZE}x{SIZE}, {n} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
