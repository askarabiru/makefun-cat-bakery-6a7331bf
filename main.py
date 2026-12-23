"""Cat secretly running a Christmas bakery PNG, stdlib only.

A ginger cat in a chef hat behind a bakery counter at night, trays of
gingerbread and cupcakes, a small Christmas tree, warm window light.
Rolling pin in both paws: caught mid-shift.
"""

import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, rgb):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(rgb)


def rect(x0, y0, x1, y1, rgb):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            put(x, y, rgb)


def ellipse(cx, cy, rx, ry, rgb):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                put(x, y, rgb)


def circle(cx, cy, r, rgb):
    ellipse(cx, cy, r, r, rgb)


def poly(points, rgb):
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys) + 1):
        nodes = []
        for i in range(len(points)):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % len(points)]
            if (y1 <= y < y2) or (y2 <= y < y1):
                nodes.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            for x in range(int(nodes[i]), int(nodes[i + 1]) + 1):
                put(x, y, rgb)


def thick(x0, y0, x1, y1, width, rgb):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        circle(x0 + (x1 - x0) * s // steps, y0 + (y1 - y0) * s // steps,
               width // 2, rgb)


FONT = {
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "I": ["01110", "00100", "00100", "00100", "00100", "00100", "01110"],
    "G": ["01110", "10001", "10000", "10111", "10001", "10001", "01111"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    " ": ["00000"] * 7,
}


def text(s, cx, y, scale, rgb):
    x = cx - (len(s) * 6 * scale - scale) // 2
    for ch in s:
        for row in range(7):
            for col in range(5):
                if FONT[ch][row][col] == "1":
                    rect(x + col * scale, y + row * scale,
                         x + (col + 1) * scale, y + (row + 1) * scale, rgb)
        x += 6 * scale


def draw():
    rect(0, 0, W, H, (44, 40, 72))          # night
    for cx, cy in ((90, 90), (220, 60), (860, 80), (950, 160), (760, 50)):
        circle(cx, cy, 5, (255, 246, 200))
    circle(920, 110, 38, (250, 240, 205))   # moon
    circle(900, 98, 34, (44, 40, 72))
    rect(60, 180, 964, 1024, (250, 226, 190))  # bakery wall warm
    rect(60, 180, 964, 252, (168, 64, 56))     # awning band
    for x in range(60, 964, 113):
        poly([(x, 252), (x + 56, 300), (x + 113, 252)], (168, 64, 56))
    text("NIGHT BAKERY", W // 2, 196, 6, (255, 240, 200))

    orange = (238, 150, 62)
    dark = (205, 112, 40)
    cream = (252, 232, 200)
    pink = (240, 160, 170)

    # cat behind counter: body mostly hidden
    ellipse(430, 640, 185, 190, orange)
    ellipse(430, 690, 112, 140, cream)
    # paws on counter holding rolling pin
    thick(300, 700, 205, 745, 48, orange)
    thick(560, 700, 655, 745, 48, orange)
    ellipse(198, 750, 40, 25, cream)
    ellipse(662, 750, 40, 25, cream)
    thick(215, 742, 645, 742, 34, (196, 150, 100))
    # head
    poly([(308, 420), (338, 285), (430, 375)], orange)
    poly([(552, 420), (522, 285), (430, 375)], orange)
    poly([(330, 395), (346, 318), (400, 368)], pink)
    poly([(530, 395), (514, 318), (460, 368)], pink)
    circle(430, 490, 162, orange)
    ellipse(430, 545, 102, 78, cream)
    for x in (382, 430, 478):
        thick(x, 350, x, 405, 14, dark)
    for cx in (368, 492):
        ellipse(cx, 488, 35, 41, (255, 255, 255))
        circle(cx, 488, 17, (52, 110, 64))
        circle(cx, 488, 8, (16, 16, 18))
        circle(cx - 6, 480, 5, (255, 255, 255))
    poly([(415, 536), (445, 536), (430, 554)], pink)
    thick(430, 554, 430, 570, 6, (120, 70, 40))
    for dy in (-15, 0, 15):
        thick(342, 548 + dy, 232, 534 + dy * 2, 5, (250, 250, 250))
        thick(518, 548 + dy, 628, 534 + dy * 2, 5, (250, 250, 250))
    # chef hat
    rect(338, 318, 522, 372, (252, 250, 246))
    circle(368, 318, 58, (252, 250, 246))
    circle(430, 292, 68, (252, 250, 246))
    circle(492, 318, 58, (252, 250, 246))
    rect(338, 356, 522, 374, (228, 222, 210))

    # Christmas tree right
    green = (46, 128, 74)
    rect(838, 720, 868, 790, (120, 80, 48))
    poly([(853, 330), (758, 560), (948, 560)], green)
    poly([(853, 440), (738, 690), (968, 690)], green)
    poly([(853, 560), (723, 800), (983, 800)], green)
    for cx, cy, col in ((853, 430, (240, 90, 90)), (800, 560, (250, 205, 80)),
                        (905, 585, (120, 190, 250)), (775, 700, (250, 205, 80)),
                        (925, 720, (240, 90, 90)), (853, 655, (240, 160, 200))):
        circle(cx, cy, 15, col)
    circle(853, 322, 20, (250, 220, 90))

    # counter
    rect(60, 790, 964, 1024, (150, 96, 58))
    rect(60, 790, 964, 824, (196, 140, 88))
    # trays: gingerbread left, cupcakes center-right
    rect(105, 845, 365, 878, (110, 110, 118))
    for cx in (155, 235, 315):
        circle(cx, 818, 24, (176, 116, 64))
        rect(cx - 20, 838, cx + 20, 862, (176, 116, 64))
        circle(cx - 8, 812, 4, (60, 40, 24))
        circle(cx + 8, 812, 4, (60, 40, 24))
        circle(cx, 848, 5, (240, 90, 90))
    rect(430, 845, 700, 878, (110, 110, 118))
    for cx, col in ((480, (240, 160, 200)), (565, (250, 240, 220)), (650, (160, 220, 200))):
        poly([(cx - 34, 845), (cx + 34, 845), (cx + 24, 812), (cx - 24, 812)], (196, 140, 88))
        ellipse(cx, 806, 38, 24, col)
        circle(cx, 778, 11, (220, 60, 70))
    # price-free chalkboard dots, hanging lights
    for cx in (180, 430, 680):
        thick(cx, 300, cx, 352, 5, (90, 70, 50))
        circle(cx, 368, 20, (255, 214, 120))


def png_bytes():
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))

    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body))

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def main():
    draw()
    data = png_bytes()
    for directory in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"):
        if directory and os.path.isdir(directory):
            with open(os.path.join(directory, "entry.png"), "wb") as fh:
                fh.write(data)
    print(f"entry.png {W}x{H} {len(data)} bytes")


if __name__ == "__main__":
    main()
