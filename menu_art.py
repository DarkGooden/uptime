"""Main-menu art for the Uptime packs: the title logo that replaces "MINECRAFT", the edition line under it and the
splash texts. Pixel art, drawn small and scaled up without smoothing so it sits well next to the game's own GUI.

Usage: python menu_art.py   (needs Pillow)
Output (client resources that KubeJS loads as a resource pack, always on):
  packs/<pack id>/overrides/kubejs/assets/minecraft/textures/gui/title/minecraft.png  (1024x256, logo in the top 176 px)
  packs/<pack id>/overrides/kubejs/assets/minecraft/textures/gui/title/edition.png    (512x64)
  shared/kubejs/assets/minecraft/texts/splashes.txt
The panorama behind the menu comes from panorama.sh (screenshots of a real server hall).
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SCALE = 4  # texture pixels per logo pixel

PACKS = {
    # face top, face bottom, extrusion, LED colour, edition text, edition colour
    "uptime": dict(top=(170, 240, 255), bottom=(47, 170, 235), side=(14, 64, 104), led=(64, 255, 96),
                   edition="DATACENTER", ed=(64, 255, 96)),
    "uptime-advanced": dict(top=(255, 214, 160), bottom=(255, 106, 48), side=(104, 34, 10), led=(255, 120, 40),
                            edition="ADVANCED", ed=(255, 140, 60)),
}

SPLASHES = """Five nines!
Have you tried turning it off and on again?
It works on my machine!
Now with hot aisles!
Cold aisle, hot aisle, happy customers!
RAID is not a backup!
Never deploy on a Friday!
Uptime is a lifestyle!
99.999% of the time, it works every time!
Ask the NOC!
Powered by coal and optimism!
Have you checked the cables?
It's always DNS!
Customers pay, racks heat up!
Keep calm and check the SLA!
Mind the brownout!
Fans go brrr!
Now with real heat!
Redundant power supplies!
Hot spares included!
No single point of failure!
Scheduled maintenance tonight!
The cloud is just someone else's rack!
All systems nominal!
Smoke test passed... literally!
Blinkenlights!
Rack it, stack it, ship it!
Latency is the enemy!
Tape is not dead!
Rebuilding array, please wait!
Exascale or bust!
Pager duty at 3 AM!
Zero downtime migration!
Better than a server closet!
Now in 2U!
The liquidator says hi!
Built from a bankrupt hosting company!
Fiber all the things!
Every emerald counts!
Thermal throttling is a feature!
Datacenter on the Moon? Why not!
Check the post-mortem!"""


def font(size):
    for name in ("impact.ttf", "ariblk.ttf", "segoeuib.ttf"):
        try:
            return ImageFont.truetype(f"C:/Windows/Fonts/{name}", size)
        except OSError:
            pass
    return ImageFont.load_default()


def mask(text, height, width):
    """The text as a 1-bit mask, about height px tall, at most width px wide."""
    size = height * 2
    while True:
        f = font(size)
        box = f.getbbox(text)
        w, h = box[2] - box[0], box[3] - box[1]
        if h <= height and w <= width:
            break
        size -= 1
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).text((-box[0], -box[1]), text, font=f, fill=255)
    return m.point(lambda v: 255 if v >= 128 else 0)


def shade(c, k):
    return tuple(max(0, min(255, int(v * k))) for v in c)


def logo(p):
    W, H, LOGO_H = 256, 64, 44  # the game draws the top 256x44 of a 256x64 texture
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    m = mask("UPTIME", 30, 232)
    ox, oy = (W - m.width) // 2 - 2, 3
    face = m.load()
    px = img.load()
    depth = 4
    for d in range(depth, 0, -1):  # extrusion down-right, darker further back
        col = shade(p["side"], 1.0 - 0.12 * (d - 1)) + (255,)
        for y in range(m.height):
            for x in range(m.width):
                if face[x, y]:
                    X, Y = ox + x + d // 2, oy + y + d
                    if 0 <= X < W and 0 <= Y < LOGO_H:
                        px[X, Y] = col
    for y in range(m.height):  # the face: vertical gradient, a light top edge, a few dark "rack slot" lines
        t = y / max(1, m.height - 1)
        c = tuple(int(p["top"][i] * (1 - t) + p["bottom"][i] * t) for i in range(3))
        for x in range(m.width):
            if not face[x, y]:
                continue
            edge_top = y == 0 or not face[x, y - 1]
            slot = y > 4 and (y - 4) % 7 == 0
            col = shade(c, 1.18) if edge_top else shade(c, 0.78) if slot else c
            px[ox + x, oy + y] = col + (255,)
    # status LEDs on the rack slots: one lit pixel at the left end of each slot line of each letter, alternating colours
    for y in range(5, m.height, 7):
        run = False
        for x in range(m.width):
            if face[x, y] and not run and (x + y) % 3 != 1:
                led = p["led"] if (x // 9 + y) % 4 else (255, 196, 48)
                px[ox + x + 1, oy + y] = led + (255,)
            run = bool(face[x, y])
    outline = img.copy()
    o = outline.load()
    for y in range(LOGO_H):  # 1 px black outline around everything drawn
        for x in range(W):
            if px[x, y][3]:
                continue
            if any(0 <= x + dx < W and 0 <= y + dy < LOGO_H and px[x + dx, y + dy][3]
                   for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                o[x, y] = (8, 10, 14, 255)
    return outline.resize((W * SCALE, H * SCALE), Image.NEAREST)


# 5x7 pixel letters for the edition line (only the ones it uses), like the game's own "JAVA EDITION"
GLYPHS = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "C": ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
}


def edition(p):
    W, H = 128, 16  # the game draws the top 98x14 of a 128x16 texture, under the logo's right half
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    px = img.load()
    text = p["edition"]
    width = len(text) * 7 - 1  # 5 px letters, 2 px apart
    ox, oy = (98 - width) // 2, 3
    for shadow, col in ((1, (8, 10, 14, 255)), (0, p["ed"] + (255,))):
        for i, ch in enumerate(text):
            for y, row in enumerate(GLYPHS[ch]):
                for x, bit in enumerate(row):
                    if bit == "1":
                        px[ox + i * 7 + x + shadow, oy + y + shadow] = col
    return img.resize((W * SCALE, H * SCALE), Image.NEAREST)


def write(rel, img):
    path = os.path.join(HERE, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path)
    return rel


if __name__ == "__main__":
    for pack_id, p in PACKS.items():
        base = f"packs/{pack_id}/overrides/kubejs/assets/minecraft/textures/gui/title"
        print(write(f"{base}/minecraft.png", logo(p)))
        print(write(f"{base}/edition.png", edition(p)))
    rel = "shared/kubejs/assets/minecraft/texts/splashes.txt"
    os.makedirs(os.path.dirname(os.path.join(HERE, rel)), exist_ok=True)
    with open(os.path.join(HERE, rel), "w", encoding="utf-8", newline="\n") as f:
        f.write(SPLASHES.strip() + "\n")
    print(f"{rel}: {len(SPLASHES.strip().splitlines())} splashes")
