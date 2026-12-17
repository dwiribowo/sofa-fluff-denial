#!/usr/bin/env python3
"""Sofa Fluff Denial - draft.

Caption candidates (culled for the obvious ones first):
 1. I did not eat the sofa.
 2. The cat did it.
 3. It exploded by itself.
 4. I was asleep the whole time.
 5. That fluff was already there.
 6. The sofa started it.
 7. I am merely the witness.
 8. Ask the cushion, it knows.
 9. My lawyer advised silence.
10. The fluff attacked first.
11. I identify as innocent.
12. Gravity did this.
13. The sofa owed me money.
14. I was framed by furniture.
15. No further questions.
Winner so far: 6, the third-thought reversal - the sofa as aggressor,
with the surprise word saved for the end of the bubble.
"""
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def set_px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(c)


def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            set_px(x, y, c)


def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                set_px(x, y, c)


def circle(cx, cy, r, c):
    ellipse(cx, cy, r, r, c)


def polygon(points, c):
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys) + 1):
        for x in range(min(xs), max(xs) + 1):
            inside = False
            j = len(points) - 1
            for i in range(len(points)):
                xi, yi = points[i]
                xj, yj = points[j]
                if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
                    inside = not inside
                j = i
            if inside:
                set_px(x, y, c)


FONT = {
    'T': ["11111", "00100", "00100", "00100", "00100"],
    'H': ["10001", "10001", "11111", "10001", "10001"],
    'E': ["11111", "10000", "11110", "10000", "11111"],
    'S': ["01111", "10000", "01110", "00001", "11110"],
    'O': ["01110", "10001", "10001", "10001", "01110"],
    'F': ["11111", "10000", "11110", "10000", "10000"],
    'A': ["01110", "10001", "11111", "10001", "10001"],
    'R': ["11110", "10001", "11110", "10100", "10010"],
    'D': ["11100", "10010", "10001", "10010", "11100"],
    'I': ["11111", "00100", "00100", "00100", "11111"],
    '.': ["00000", "00000", "00000", "00000", "00110"],
    '!': ["00100", "00100", "00100", "00000", "00100"],
    ' ': ["00000"] * 5,
}


def text(x, y, s, scale, c):
    for ch in s:
        glyph = FONT[ch]
        for row in range(5):
            for col in range(5):
                if glyph[row][col] == '1':
                    rect(x + col * scale, y + row * scale,
                         x + (col + 1) * scale, y + (row + 1) * scale, c)
        x += 6 * scale


WALL = (238, 226, 201)
FLOOR = (176, 132, 92)
SOFA = (74, 116, 140)
SOFA_D = (54, 90, 112)
FLUFF = (250, 248, 240)
DOG = (214, 164, 92)
DOG_D = (170, 120, 62)
INK = (40, 36, 32)

# room
rect(0, 0, W, 720, WALL)
rect(0, 720, W, H, FLOOR)
for i in range(6):  # floorboards
    rect(0, 760 + i * 46, W, 764 + i * 46, (150, 110, 74))
ellipse(430, 905, 380, 85, (156, 74, 66))   # rug
ellipse(430, 905, 330, 68, (176, 92, 80))
# crooked picture frame, knocked during the "attack"
polygon([(96, 96), (286, 70), (306, 240), (116, 266)], (120, 88, 54))
polygon([(118, 112), (270, 90), (286, 224), (134, 246)], (196, 220, 232))
circle(205, 150, 26, (244, 196, 84))

# sofa: back, arms, seat, torn cushion
rect(90, 380, 760, 700, SOFA)
rect(90, 380, 760, 470, SOFA_D)
rect(60, 500, 170, 760, SOFA_D)
rect(680, 500, 790, 760, SOFA_D)
rect(170, 590, 680, 720, SOFA)
# jagged tear in the cushion, springs escaping
polygon([(300, 470), (350, 520), (395, 478), (445, 528), (490, 482),
         (530, 530), (560, 590), (260, 590)], (240, 236, 224))
for sx in (360, 440, 505):  # springs: stacked rings
    for k in range(4):
        ellipse(sx, 545 - k * 22, 26, 9, (90, 90, 96))
        ellipse(sx, 545 - k * 22, 17, 5, (240, 236, 224))
for cx, cy, r in [(330, 500, 55), (430, 480, 70), (510, 520, 50),
                  (380, 560, 60), (480, 580, 45), (300, 575, 38),
                  (545, 470, 34)]:
    circle(cx, cy, r, FLUFF)
    circle(cx - r // 2, cy + r // 3, r // 2, (236, 232, 220))

# fluff scattered on the floor, in clusters
for cx, cy, r in [(240, 820, 40), (420, 880, 55), (600, 830, 38),
                  (150, 920, 48), (700, 920, 42), (330, 790, 26),
                  (540, 945, 30)]:
    circle(cx, cy, r, FLUFF)
    circle(cx + r // 2, cy - r // 3, r // 2, FLUFF)
    circle(cx - r // 2, cy - r // 4, r // 2, (236, 232, 220))

# dog sitting right of the sofa, facing viewer
ellipse(855, 760, 105, 150, DOG)          # body
circle(855, 560, 95, DOG)                  # head
ellipse(770, 540, 34, 80, DOG_D)           # ears
ellipse(940, 540, 34, 80, DOG_D)
ellipse(855, 605, 52, 38, (240, 214, 170))  # muzzle
circle(820, 545, 11, INK)                   # eyes
circle(890, 545, 11, INK)
ellipse(855, 585, 20, 14, INK)              # nose
rect(760, 860, 820, 940, DOG_D)             # legs
rect(890, 860, 950, 940, DOG_D)
# one paw raised, pointing accusingly at the sofa
polygon([(790, 700), (700, 610), (735, 575), (825, 665)], DOG)
circle(712, 592, 30, DOG)
for tx in (688, 712, 736):  # toes
    circle(tx, 568, 12, DOG_D)
# innocent raised eyebrows
polygon([(792, 512), (842, 498), (844, 510), (794, 524)], DOG_D)
polygon([(868, 498), (918, 512), (916, 524), (866, 510)], DOG_D)
# halo of pure innocence
ellipse(855, 448, 72, 20, (246, 205, 84))
ellipse(855, 448, 52, 11, WALL)
# the evidence: a beard of sofa fluff stuck to the muzzle
for cx, cy, r in [(812, 632, 26), (855, 648, 30), (898, 632, 26),
                  (832, 668, 22), (878, 668, 22)]:
    circle(cx, cy, r, FLUFF)
circle(855, 612, 14, FLUFF)

# speech bubble, sized to actually hold the denial
ellipse(520, 185, 400, 145, (255, 255, 255))
polygon([(770, 285), (845, 310), (810, 465)], (255, 255, 255))
text(290, 122, "THE SOFA", 10, INK)
text(205, 208, "STARTED IT!", 10, INK)


def write_png(path):
    raw = b''.join(b'\x00' + bytes(px[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))

    def chunk(tag, data):
        return (struct.pack('>I', len(data)) + tag + data +
                struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff))

    png = (b'\x89PNG\r\n\x1a\n' +
           chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0)) +
           chunk(b'IDAT', zlib.compress(raw, 9)) +
           chunk(b'IEND', b''))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'wb') as f:
        f.write(png)


if __name__ == '__main__':
    write_png('/output/entry.png')
