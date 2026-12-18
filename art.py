"""Pack art for Modrinth: an icon per pack, rendered from the Advanced Datacenter textures, and gallery images made
from the mod's in-game screenshots (../datacenter/docs/wiki/images/screenshots, taken by its tools/showcase.sh).

Usage: python art.py   (needs Pillow and the datacenter repo next to this one)
Output: art/<pack id>/icon.png (512x512) and art/<pack id>/gallery/*.png (1600x900)
"""
import os, sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
DATACENTER = os.path.normpath(os.path.join(HERE, "..", "datacenter"))
SHOTS = os.path.join(DATACENTER, "docs", "wiki", "images", "screenshots")
sys.path.insert(0, os.path.join(DATACENTER, "tools"))
import render_icons as ri  # noqa: E402  the mod's own renderer: same textures, same rack layout

GREEN = (64, 255, 96)
PACKS = {
    "uptime": {"title": "UPTIME", "sub": None, "accent": (47, 212, 255), "leds": GREEN, "bg": ((10, 24, 40), (4, 8, 14)),
               "gallery": [("front_day", "shot_front_day.png", "Build a real server hall"),
                           ("hot_aisle", "shot_hot_aisle.png", "Hot aisles and in-row cooling"),
                           ("noc", "shot_noc.png", "Watch it live on the NOC wall"),
                           ("coin", "shot_array.png", "Mine DataCoin and play the market"),
                           ("server", "gui_server.png", "Build every server part by part"),
                           ("contracts", "gui_billing.png", "Customers pay as long as you keep the SLA"),
                           ("night", "shot_close_night.png", "A hall that glows at night")]},
    "uptime-advanced": {"title": "UPTIME", "sub": "ADVANCED", "accent": (255, 106, 48), "leds": (255, 120, 40),
                        "bg": ((40, 14, 8), (10, 4, 4)),
                        "gallery": [("front_night", "shot_front_night.png", "Five nines or bust"),
                                    ("production", "shot_production.png", "Make every chip yourself"),
                                    ("multiblocks", "shot_multiblocks.png", "Arc furnace and lithography cleanroom"),
                                    ("containment", "shot_containment.png", "Contain the heat or lose the customer"),
                                    ("hot_aisle", "shot_hot_aisle.png", "Hot aisle, cold aisle: facing matters"),
                                    ("san", "gui_san.png", "Carve your storage into a SAN"),
                                    ("server", "gui_server.png", "Overclock, ECC and hypervisors")]},
}


def font(name, size):
    try:
        return ImageFont.truetype(f"C:/Windows/Fonts/{name}", size)
    except OSError:
        return ImageFont.load_default()


def rack(leds):
    """The populated rack, with its green status LEDs recoloured for the pack."""
    front = ri.populated_rack_front()
    px = front.load()
    for x in range(front.width):
        for y in range(front.height):
            if px[x, y][:3] == GREEN:
                px[x, y] = leds + (255,)
    top = Image.open(os.path.join(ri.TEX, "block", "rack_top.png")).convert("RGBA")
    return ri.iso_block(top, front, ri.tall_tex("rack_side"), ri.tall_tex("rack_glass"), tall=2, size=640, s=170)


def gradient(size, inner, outer):
    w, h = size
    img = Image.new("RGBA", size)
    d = ImageDraw.Draw(img)
    for r in range(max(w, h), 0, -2):  # radial: inner colour in the middle
        t = r / max(w, h)
        c = tuple(int(inner[i] * (1 - t) + outer[i] * t) for i in range(3))
        d.ellipse([w / 2 - r, h * 0.42 - r, w / 2 + r, h * 0.42 + r], fill=c + (255,))
    return img


def icon(pack_id, p):
    S = 512
    img = gradient((S, S), *p["bg"])
    grid = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grid)
    for x in range(0, S, 32):  # faint grid (drawn on its own layer: ImageDraw replaces alpha instead of blending)
        gd.line([(x, 0), (x, S)], fill=p["accent"] + (22,))
        gd.line([(0, x), (S, x)], fill=p["accent"] + (22,))
    img.alpha_composite(grid)
    r = rack(p["leds"])
    r = r.crop(r.getbbox())
    r = r.resize((int(r.width * 300 / r.height), 300), Image.LANCZOS)
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([S / 2 - 150, 40, S / 2 + 150, 360], fill=p["accent"] + (70,))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(40)))
    img.alpha_composite(r, ((S - r.width) // 2, 18))
    d = ImageDraw.Draw(img)
    title_font = font("segoeuib.ttf", 92 if not p["sub"] else 80)
    ty = 345 if not p["sub"] else 328
    tw = d.textlength(p["title"], font=title_font)
    d.text(((S - tw) / 2 + 3, ty + 3), p["title"], font=title_font, fill=(0, 0, 0, 180))
    d.text(((S - tw) / 2, ty), p["title"], font=title_font, fill=(240, 245, 250, 255))
    if p["sub"]:
        sub_font = font("segoeuib.ttf", 40)
        sw = d.textlength(p["sub"], font=sub_font)
        d.rounded_rectangle([(S - sw) / 2 - 16, 432, (S + sw) / 2 + 16, 484], radius=10, fill=p["accent"] + (255,))
        d.text(((S - sw) / 2, 434), p["sub"], font=sub_font, fill=(20, 8, 4, 255))
    else:
        d.rectangle([(S - tw) / 2, 452, (S + tw) / 2, 458], fill=p["accent"] + (255,))
    out = os.path.join(HERE, "art", pack_id)
    os.makedirs(out, exist_ok=True)
    img.convert("RGB").save(os.path.join(out, "icon.png"))


def gallery(pack_id, p):
    out = os.path.join(HERE, "art", pack_id, "gallery")
    os.makedirs(out, exist_ok=True)
    name = p["title"] + (" " + p["sub"] if p["sub"] else "")
    for i, (slug, shot, caption) in enumerate(p["gallery"], 1):
        img = Image.open(os.path.join(SHOTS, shot)).convert("RGBA")
        w, h = img.size
        band = Image.new("RGBA", img.size, (0, 0, 0, 0))
        bd = ImageDraw.Draw(band)
        for y in range(190):
            bd.line([(0, y), (w, y)], fill=(6, 8, 12, int(235 * (1 - y / 190) ** 0.9)))
            bd.line([(0, h - 1 - y), (w, h - 1 - y)], fill=(6, 8, 12, int(170 * max(0, 1 - y / 130) ** 1.3)))
        img.alpha_composite(band)
        f_title, f_cap, f_small = font("segoeuib.ttf", 52), font("segoeuib.ttf", 34), font("segoeui.ttf", 22)
        shadow = Image.new("RGBA", img.size, (0, 0, 0, 0))
        sd = ImageDraw.Draw(shadow)
        for xy, text, f in (((46, 26), name, f_title), ((46, 104), "Minecraft 1.21.1 · NeoForge modpack", f_small),
                            ((46, h - 68), caption, f_cap)):
            sd.text(xy, text, font=f, fill=(0, 0, 0, 230))
        img.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(3)))
        d = ImageDraw.Draw(img)
        d.text((44, 24), name, font=f_title, fill=(240, 245, 250, 255))
        tw = d.textlength(name, font=f_title)
        d.rectangle([44, 90, 44 + tw, 95], fill=p["accent"] + (255,))
        d.text((44, 102), "Minecraft 1.21.1 · NeoForge modpack", font=f_small, fill=(205, 212, 220, 255))
        d.text((44, h - 70), caption, font=f_cap, fill=(240, 245, 250, 255))
        img.convert("RGB").save(os.path.join(out, f"{i:02d}_{slug}.png"))


if __name__ == "__main__":
    for pack_id, p in PACKS.items():
        icon(pack_id, p)
        gallery(pack_id, p)
        print(f"art/{pack_id}: icon + {len(p['gallery'])} gallery images")
