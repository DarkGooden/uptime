"""The quest book's look: Heracles restyled like Advanced Datacenter's screens, dark slate panels and a blue accent.

Reads Heracles' own GUI textures from its jar (the version in packs/uptime/lock.json), recolours them with the palette
below (shapes and nine-slice borders stay as they are) and writes them with their .mcmeta to
shared/kubejs/assets/heracles/, plus theme.json (the text colours). KubeJS loads kubejs/assets as a resource pack, so
both packs get it. The quest map background is drawn here: a raised datacenter floor, one tile per two quest slots.

Usage: python questbook.py   (run it again after a Heracles update)
"""
import glob, io, json, os, shutil, sys, zipfile

import requests
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "shared", "kubejs", "assets", "heracles")
GUI = "assets/heracles/textures/gui/"

# Advanced Datacenter's screen colours (see its client screens)
BG0, BG1, BG2 = "0c1014", "101419", "1a2028"
P1, P2, P3, BORDER, HI = "2a323c", "3a4552", "46525f", "5e6b78", "7a8896"
TEXT, DIM = "e3e8ee", "8a96a3"
ACC_D, ACC, ACC_L = "1f6fd0", "2f8cff", "6ab0ff"
GOOD, GOOD_D = "3aa66a", "2c8552"

# Heracles' greys -> slate. Applied to every texture listed in PANELS, after the per-file map.
COMMON = {
    "1e1e1f": BG0, "242425": BG1, "313233": BG2, "333334": BG2, "3a3a3b": "222a33", "3f4041": P1,
    "48494a": P1, "58585a": P2, "585659": P2, "5a5b5c": P2, "6d6d6e": BORDER, "7b7b7c": HI,
    "8c8d90": BORDER, "a8a8a8": BORDER, "b1b2b5": P3, "c6c6c6": P1, "d0d1d4": P2,
    "e3e3e5": "465260", "ecedee": "4e5b69", "e0e0e1": "52606e", "eff0f0": "5a6876", "f4f4f5": BORDER, "f9f9f9": HI,
    # the green primary / selected style -> blue accent
    "3c8527": ACC_D, "4f913c": "3a86e8", "639d52": "4a9bff", "72a763": ACC_L,
    "2a641c": "2a7ae0", "1d4d13": "143f78", "699260": "5aa6ff", "7fa277": "7ab8ff", "a5bea0": "9ccbff",
}
PER_FILE = {
    "sprites/screen/sidebar": {"000000": (BG1, 240)},
    "sprites/heading/separator": {"000000": (BG1, 240)},
    "sprites/screen/content_header": {"585659": BORDER},
    "sprites/screen/sidebar_header": {"585659": BORDER, "a8a8a8": P2},
    "sprites/groups/selected": {"5a5b5c": ACC, "2b2c2c": ACC_D, "48494a": "24384f"},
    "sprites/groups/normal": {"2b2c2c": BG0},
    "sprites/heading/group_list_entry_background_selected": {"ffffff": (ACC, 70)},
    "sprites/tab/hovered": {"b1b2b5": P3},
    "sprites/dropdown/entry_hovered": {"48494a": P2},
    "sprites/textbox/entry_hovered": {"48494a": P2},
    "sprites/textbox/disabled": {"d0d1d4": P1, "b1b2b5": P2},
    "sprites/buttons/disabled": {"d0d1d4": P1, "b1b2b5": "323b46", "8c8d90": P2},
    "sprites/lists/scroll/thumb": {"e6e8eb": BORDER, "f5f6f7": HI, "f0f1f3": HI, "f9fafa": HI, "000000": BG0},
    "sprites/modal/modal_background_0": {"c6c6c6": P2, "ffffff": BORDER, "555555": BG2},
    "sprites/modal/modal_background_1": {"373737": P1, "ffffff": BORDER},
    "sprites/modal/dropdown_background": {"373737": P1, "ffffff": BORDER},
    "sprites/widgets/background": {"808080": (P1, 210), "909090": P2, "888888": "33404c"},
    "sprites/widgets/background2": {"808080": (P1, 210), "909090": P2},
    "sprites/widgets/summary_background_locked": {"000000": ("141a21", 235), "000080": P2},
    "sprites/widgets/summary_background_in_progress": {"000000": ("141a21", 235), "ffffff": ACC},
    "sprites/widgets/summary_background_completed": {"000000": ("141a21", 235), "c7c700": "e0c23f"},
    "sprites/widgets/summary_background_completed_claimed": {"000000": ("141a21", 235), "32c143": GOOD},
    "sprites/widgets/progress_bar_0": {"707070": P1, "808080": P2},
    "sprites/widgets/progress_bar_1": {"04cb40": GOOD, "808080": P2},
    "sprites/widgets/progress_bar_2": {"5691ff": ACC},
    "sprites/widgets/selected_reward": {"a8eff0": ACC_L},
    "sprites/pinned/pinned": {"808080": (P1, None)},
    "sprites/pinned/pinned_hovered": {"a0a0a0": (P2, None), "818181": (BORDER, None)},
    "sprites/pinned/pinned_fake_popup_background": {"000000": (BG1, 220)},
    "sprites/pinned/pinned_fake_popup_border": {"000000": (BG1, 160), "808080": BORDER},
    "sprites/screen/widgets": {"d0d1d4": DIM, "8cb3ff": ACC_L, "a0e081": "7ed69a"},
    "sprites/context/divider": {},
}
PANELS = ["sprites/screen/", "sprites/tab/", "sprites/groups/background", "sprites/groups/normal",
          "sprites/groups/selected", "sprites/heading/group_list_entry", "sprites/heading/separator",
          "sprites/buttons/normal", "sprites/buttons/hovered", "sprites/buttons/disabled", "sprites/buttons/primary/",
          "sprites/buttons/toggle/", "sprites/buttons/item_background", "sprites/context/", "sprites/dropdown/entry",
          "sprites/dropdown/list", "sprites/textbox/", "sprites/lists/entry", "sprites/lists/scroll/",
          "sprites/modal/modal", "sprites/modal/dropdown_background", "sprites/widgets/background",
          "sprites/widgets/summary_background", "sprites/widgets/progress_bar", "sprites/widgets/selected_reward",
          "sprites/pinned/", "quest_backgrounds/"]

# quest shapes: 5 frames side by side (locked, unlocked, claimable, completed, hover)
SHAPES = {
    "48494a": "232a33", "37373b": BG2, "101010": "07090b",           # locked
    "717178": "2a5c96", "51515a": "1f4775", "1e1e22": "0d1e33",      # unlocked: the accent
    "52a535": GOOD, "3c8527": GOOD_D, "0c3f13": "0c3a22",            # completed
}                                                                    # claimable keeps Heracles' orange

THEME = {
    "questsScreen": {"headerTitle": TEXT, "headerGroupsTitle": DIM, "groupName": TEXT},
    "questScreen": {"taskTitle": TEXT, "taskDescription": DIM, "taskProgress": TEXT, "taskNestedTitle": DIM,
                    "taskSubmit": TEXT, "taskSubmitDisabled": "5e6b78", "rewardTitle": TEXT, "rewardDescription": DIM,
                    "taskRewardStatusHeading": BG0, "summaryTitle": TEXT, "summaryProgress": TEXT,
                    "summaryDescription": DIM, "tabButton": TEXT, "tabButtonSelected": "ffffff"},
    "generic": {"buttonActive": TEXT, "buttonInactive": "6b7785"},
    "modals": {"title": TEXT, "rewardsAmount": TEXT},
    "pinnedQuests": {"title": DIM, "quest": TEXT, "task": TEXT},
    "toasts": {"title": "f0b030", "claimedTitle": "7ed69a", "tutorialTitle": TEXT, "content": TEXT,
               "tutorialContent": DIM, "keybinding": ACC_L},
}


def heracles_jar():
    lock = json.load(open(os.path.join(HERE, "packs", "uptime", "lock.json"), encoding="utf-8"))
    vid = lock["versions"]["odyssey-quests"]
    v = requests.get(f"https://api.modrinth.com/v2/version/{vid}", headers={"User-Agent": "uptime-modpack-builder/1.0"},
                     timeout=60).json()
    f = next(x for x in v["files"] if x["primary"])
    for path in glob.glob(os.path.join(HERE, "test", "*", "mods", f["filename"])):
        return open(path, "rb").read()
    return requests.get(f["url"], timeout=120).content


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def recolor(im, mapping):
    """mapping: 'rrggbb' -> 'rrggbb' (keeps alpha) or ('rrggbb', alpha or None to keep)."""
    table = {}
    for k, v in mapping.items():
        col, a = (v, None) if isinstance(v, str) else v
        table[rgb(k)] = (rgb(col), a)
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            hit = table.get((r, g, b))
            if hit:
                (nr, ng, nb), na = hit
                px[x, y] = (nr, ng, nb, a if na is None else na)
    return im


def floor_tile():
    """The quest map: a dark raised floor. Nine-slice, 2 px border; the 252 px centre tiles, so tiles are 36 px."""
    im = Image.new("RGBA", (256, 256), rgb(BG1) + (246,))
    d = ImageDraw.Draw(im)
    for t in range(2, 254, 36):
        d.line([(t, 2), (t, 253)], fill=rgb("161c23") + (255,))          # seams
        d.line([(2, t), (253, t)], fill=rgb("161c23") + (255,))
        d.line([(t + 1, 2), (t + 1, 253)], fill=rgb("131820") + (250,))
        d.line([(2, t + 1), (253, t + 1)], fill=rgb("131820") + (250,))
        for u in range(2, 254, 36):                                       # a screw at each tile corner
            im.putpixel((t + 3, u + 3), rgb("1c232c") + (255,))
    d.rectangle([0, 0, 255, 255], outline=rgb(P2) + (255,))
    d.rectangle([1, 1, 254, 254], outline=rgb(BG0) + (255,))
    return im


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    z = zipfile.ZipFile(io.BytesIO(heracles_jar()))
    names = set(z.namelist())
    count = 0
    for name in sorted(names):
        if not (name.startswith(GUI) and name.endswith(".png")):
            continue
        rel = name[len(GUI):-4]
        if not any(rel.startswith(p) for p in PANELS):
            continue
        im = Image.open(io.BytesIO(z.read(name))).convert("RGBA")
        if rel == "sprites/screen/content":
            im = floor_tile()
        elif rel.startswith("quest_backgrounds/"):
            im = recolor(im, SHAPES)
        else:
            im = recolor(im, {**COMMON, **PER_FILE.get(rel, {})})
        target = os.path.join(OUT, "textures", "gui", *rel.split("/")) + ".png"
        os.makedirs(os.path.dirname(target), exist_ok=True)
        im.save(target, optimize=True)
        if name + ".mcmeta" in names:  # nine-slice and animation data must come from the same pack as the png
            open(target + ".mcmeta", "wb").write(z.read(name + ".mcmeta"))
        count += 1
    with open(os.path.join(OUT, "theme.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump({k: {n: "#" + c for n, c in v.items()} for k, v in THEME.items()}, f, indent=1)
        f.write("\n")
    print(f"questbook theme: {count} textures + theme.json in {os.path.relpath(OUT, HERE)}")


if __name__ == "__main__":
    sys.exit(main())
