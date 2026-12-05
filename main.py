#!/usr/bin/env python3
"""make.fun entry: Draw the Cutest Puppy.

A program that draws one cute puppy face, entirely with code, and
writes a single 1024x1024 PNG to /output/entry.png (or to the directory
named by $MAKEFUN_OUTPUT_DIR when set).

Design (D1, front big-head puppy): a huge round cream head filling
more than half the frame, long brown floppy ears drooping on both
sides, oversized round eyes with highlights, a small black nose, a
tiny pink tongue peeking out, a light-brown patch, a small red bow,
on a soft light-blue round backdrop.

Only the Python standard library is used. The picture is rendered
into a 2x supersampled pixel buffer with analytic scanline fills
(circles, ellipses and polygons), downsampled for smooth edges, and
encoded as PNG by hand (zlib + struct). No network, no third-party
modules, no image files are read.
"""

import math
import os
import struct
import zlib
from pathlib import Path

# ---------------------------------------------------------------- canvas
SIZE = 1024          # final image size in pixels
SS = 2               # supersample factor
W = SIZE * SS
H = SIZE * SS

# ---------------------------------------------------------------- colours
SKY = (156, 207, 230)        # light blue backdrop
SKY_SOFT = (205, 238, 251)   # paler blue disc behind the head
OUTLINE = (232, 181, 126)    # warm rim around the head
CREAM = (255, 241, 214)      # face
CREAM_LIGHT = (255, 251, 240)  # muzzle
PATCH = (240, 203, 160)      # light brown patch on the forehead
EAR = (156, 107, 60)         # floppy ears
EAR_INNER = (122, 78, 40)    # inner ear
DARK = (43, 33, 24)          # eyes and nose
WHITE = (255, 255, 255)      # eye highlights
NOSE = (36, 26, 18)
TONGUE = (255, 159, 176)     # pink tongue
TONGUE_LINE = (230, 110, 130)
BLUSH = (255, 194, 205)      # cheek blush
BOW = (229, 72, 77)          # red bow
BOW_DARK = (198, 47, 52)
MOUTH = (90, 60, 40)

buf = bytearray(W * H * 3)


def _set(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i] = color[0]
        buf[i + 1] = color[1]
        buf[i + 2] = color[2]


def _row_span(y, x0, x1, color):
    """Fill one horizontal run on scanline y (clipped to the canvas)."""
    if y < 0 or y >= H:
        return
    x0 = max(0, int(math.ceil(x0)))
    x1 = min(W - 1, int(math.floor(x1)))
    if x1 < x0:
        return
    i = (y * W + x0) * 3
    span = bytes(color) * (x1 - x0 + 1)
    buf[i:i + len(span)] = span


def disc(cx, cy, r, color):
    """Filled circle, centre (cx, cy), radius r, in final-size coords."""
    cx *= SS
    cy *= SS
    r *= SS
    y0 = int(cy - r)
    y1 = int(cy + r)
    for y in range(max(0, y0), min(H - 1, y1) + 1):
        dy = (y + 0.5 - cy) / r
        if abs(dy) >= 1.0:
            continue
        dx = r * math.sqrt(1.0 - dy * dy)
        _row_span(y, cx - dx, cx + dx, color)


def ellipse(cx, cy, rx, ry, color):
    """Filled ellipse, centre (cx, cy), radii rx/ry, final-size coords."""
    cx *= SS
    cy *= SS
    rx *= SS
    ry *= SS
    y0 = int(cy - ry)
    y1 = int(cy + ry)
    for y in range(max(0, y0), min(H - 1, y1) + 1):
        dy = (y + 0.5 - cy) / ry
        if abs(dy) >= 1.0:
            continue
        dx = rx * math.sqrt(1.0 - dy * dy)
        _row_span(y, cx - dx, cx + dx, color)


def polygon(points, color):
    """Filled polygon; points are (x, y) in final-size coordinates."""
    pts = [(x * SS, y * SS) for x, y in points]
    ys = [p[1] for p in pts]
    y0 = int(max(0, min(ys)))
    y1 = int(min(H - 1, max(ys)))
    n = len(pts)
    for y in range(y0, y1 + 1):
        yc = y + 0.5
        xs = []
        for i in range(n):
            x1, y1p = pts[i]
            x2, y2p = pts[(i + 1) % n]
            if (y1p <= yc < y2p) or (y2p <= yc < y1p):
                t = (yc - y1p) / (y2p - y1p)
                xs.append(x1 + t * (x2 - x1))
        xs.sort()
        for k in range(0, len(xs) - 1, 2):
            _row_span(y, xs[k], xs[k + 1], color)


def arc_dots(cx, cy, rx, ry, a0, a1, steps, r, color):
    """A curved line drawn as a chain of small discs (angles in radians)."""
    for i in range(steps + 1):
        a = a0 + (a1 - a0) * i / steps
        disc(cx + rx * math.cos(a), cy + ry * math.sin(a), r, color)


def rounded_rect(x0, y0, x1, y1, rad, color):
    """Filled rectangle with rounded corners."""
    polygon([(x0 + rad, y0), (x1 - rad, y0), (x1, y0 + rad), (x1, y1 - rad),
             (x1 - rad, y1), (x0 + rad, y1), (x0, y1 - rad), (x0, y0 + rad)],
            color)
    disc(x0 + rad, y0 + rad, rad, color)
    disc(x1 - rad, y0 + rad, rad, color)
    disc(x0 + rad, y1 - rad, rad, color)
    disc(x1 - rad, y1 - rad, rad, color)


# ---------------------------------------------------------------- drawing
def draw():
    # Backdrop: light blue all over, paler disc behind the head.
    for y in range(H):
        _row_span(y, 0, W - 1, SKY)
    disc(512, 512, 470, SKY_SOFT)

    # Head: warm rim, then the big cream face (radius 300 of 1024).
    disc(512, 555, 310, OUTLINE)
    disc(512, 555, 300, CREAM)

    # Floppy ears hang down beside the face, overlapping its rim.
    # Left ear: long droopy flap from the top of the head down the side.
    polygon([(360, 315), (285, 330), (175, 430), (125, 580), (150, 745),
             (250, 720), (300, 520), (330, 400)], EAR)
    polygon([(320, 360), (270, 380), (215, 470), (195, 600), (225, 690),
             (270, 620), (295, 480)], EAR_INNER)
    # Right ear, mirrored.
    polygon([(664, 315), (739, 330), (849, 430), (899, 580), (874, 745),
             (774, 720), (724, 520), (694, 400)], EAR)
    polygon([(704, 360), (754, 380), (809, 470), (829, 600), (799, 690),
             (754, 620), (729, 480)], EAR_INNER)

    # Light-brown patch over the upper-left forehead.
    ellipse(400, 345, 118, 74, PATCH)

    # Eyes: oversized, dark, with two white highlights each.
    for ex in (408, 616):
        disc(ex, 540, 58, DARK)
        disc(ex - 18, 518, 20, WHITE)
        disc(ex + 20, 556, 8, WHITE)

    # Cheek blush.
    ellipse(318, 662, 44, 28, BLUSH)
    ellipse(706, 662, 44, 28, BLUSH)

    # Muzzle, nose, mouth, tongue.
    ellipse(512, 688, 152, 96, CREAM_LIGHT)
    ellipse(512, 640, 56, 38, NOSE)
    disc(494, 628, 10, WHITE)
    # Mouth: one gentle smile curve dropping from under the nose.
    arc_dots(512, 676, 62, 42, math.pi * 0.15, math.pi * 0.85, 14, 5, MOUTH)
    # Tongue peeking out below the mouth.
    rounded_rect(470, 706, 554, 800, 40, TONGUE)
    disc(512, 800, 42, TONGUE)
    polygon([(508, 728), (516, 728), (516, 786), (508, 786)], TONGUE_LINE)

    # Little red bow on the upper-right of the head.
    polygon([(745, 335), (705, 295), (705, 375)], BOW)
    polygon([(745, 335), (785, 295), (785, 375)], BOW)
    disc(745, 335, 24, BOW_DARK)
    polygon([(745, 359), (728, 394), (762, 394)], BOW_DARK)


# ---------------------------------------------------------------- PNG out
def downsample():
    """Average each 2x2 supersampled block into one output pixel."""
    out = bytearray(SIZE * SIZE * 3)
    for y in range(SIZE):
        sy = y * SS
        for x in range(SIZE):
            sx = x * SS
            o = (y * SIZE + x) * 3
            for c in range(3):
                s = 0
                for dy in (0, 1):
                    base = ((sy + dy) * W + sx) * 3 + c
                    s += buf[base] + buf[base + 3]
                out[o + c] = (s + 2) // 4
    return out


def _chunk(kind, data):
    block = kind + data
    return (struct.pack(">I", len(data)) + block +
            struct.pack(">I", zlib.crc32(block) & 0xFFFFFFFF))


def encode_png(rgb):
    raw = bytearray()
    stride = SIZE * 3
    for y in range(SIZE):
        raw.append(0)  # filter: none
        raw += rgb[y * stride:(y + 1) * stride]
    png = bytearray(b"\x89PNG\r\n\x1a\n")
    png += _chunk(b"IHDR", struct.pack(">IIBBBBB", SIZE, SIZE, 8, 2, 0, 0, 0))
    png += _chunk(b"IDAT", zlib.compress(bytes(raw), 6))
    png += _chunk(b"IEND", b"")
    return bytes(png)


def main():
    draw()
    rgb = downsample()
    png = encode_png(rgb)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.png"
    out_path.write_bytes(png)
    print(f"Wrote {out_path} ({len(png)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
