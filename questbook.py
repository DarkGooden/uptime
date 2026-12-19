"""The quest book's look: FTB Quests restyled like Advanced Datacenter's screens, dark slate panels and a blue accent.

Reads FTB Quests' own theme (assets/ftbquests/ftb_quests_theme.txt, from the jar pinned in packs/uptime/lock.json),
replaces the colours with the palette below and writes it to shared/kubejs/assets/ftbquests/, with the quest map
background drawn here: a raised datacenter floor. KubeJS loads kubejs/assets as a resource pack, so both packs get it.

Usage: python questbook.py   (run it again after an FTB Quests update)
"""
import glob, json, os, re, sys, zipfile

import requests
from PIL import Image, ImageDraw

import build

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "shared", "kubejs", "assets")

# Advanced Datacenter's GUI palette
BG0, BG1, BG2, P1, P2, BORDER, TEXT, ACC = "0c1014", "101419", "1a2028", "2a323c", "3a4552", "5e6b78", "e3e8ee", "2f8cff"
GREEN, ORANGE = "3aa66a", "f0a030"

THEME = {
    "background": "uptime:textures/gui/quest_floor.png; tile_size=64",
    "chapter_panel_background": f"hollow_rectangle:{{{{widget_border}}}}; round_edges + #F2{BG2}; padding=1",
    "key_reference_background": f"hollow_rectangle:{{{{widget_border}}}}; round_edges + #F2{BG2}; padding=1",
    "context_menu": f"hollow_rectangle:{{{{widget_border}}}}; round_edges + #F5{BG2}; padding=1",
    "selected_chapter_highlight_1": f"#60{ACC}",
    "selected_chapter_highlight_2": f"#28{ACC}",
    "text_color": f"#{TEXT}",
    "hover_text_color": "#7FB8FF",
    "disabled_text_color": "#6B7682",
    "widget_border": f"#{BORDER}",
    "widget_background": f"#66{P1}",
    "symbol_in": f"#{ACC}",
    "symbol_out": "#1F5FAF",
    "tasks_text_color": "#7FB8FF",
    "rewards_text_color": f"#{ORANGE}",
    "quest_view_title": "#8FA0B0",
    "quest_completed_color": f"#C8{GREEN}",
    "quest_started_color": f"#C8{ACC}",
    "quest_not_started_color": f"#96{TEXT}",
    "quest_locked_color": f"#FF{BORDER}",
    "dependency_line_completed_color": f"#{GREEN}",
    "dependency_line_uncompleted_color": f"#B4{BORDER}",
    "dependency_line_unavailable_color": f"#64{P2}",
    "dependency_line_requires_color": f"#{ACC}",
    "dependency_line_required_for_color": f"#{ORANGE}",
}


def ftbquests_jar():
    lock = json.load(open(os.path.join(HERE, "packs", "uptime", "lock.json"), encoding="utf-8"))
    f = build.files_by_id([lock["files"]["ftb-quests-forge"]])[lock["files"]["ftb-quests-forge"]]
    for path in glob.glob(os.path.join(HERE, "test", "*", "mods", f["fileName"])):
        return zipfile.ZipFile(path)
    import io
    return zipfile.ZipFile(io.BytesIO(requests.get(build.url(f), timeout=120).content))


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def floor_tile():
    """The quest map: a dark raised floor, one 64 px tile (two quests wide) with seams and a screw in the corner."""
    im = Image.new("RGBA", (64, 64), rgb(BG1) + (255,))
    d = ImageDraw.Draw(im)
    d.line([(0, 0), (63, 0)], fill=rgb("161c23") + (255,))
    d.line([(0, 0), (0, 63)], fill=rgb("161c23") + (255,))
    d.line([(0, 1), (63, 1)], fill=rgb("131820") + (255,))
    d.line([(1, 0), (1, 63)], fill=rgb("131820") + (255,))
    for x, y in ((4, 4), (59, 4), (4, 59), (59, 59)):
        im.putpixel((x, y), rgb("1c232c") + (255,))
    return im


def main():
    theme = ftbquests_jar().read("assets/ftbquests/ftb_quests_theme.txt").decode("utf-8")
    missing = []
    for key, value in THEME.items():
        theme, n = re.subn(rf"^({re.escape(key)}:\s*).*$", lambda m: m.group(1) + value, theme, count=1, flags=re.M)
        if not n:
            missing.append(key)
    if missing:
        raise SystemExit(f"FTB Quests' theme has no {missing}: update THEME")
    os.makedirs(os.path.join(OUT, "ftbquests"), exist_ok=True)
    with open(os.path.join(OUT, "ftbquests", "ftb_quests_theme.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(theme)
    os.makedirs(os.path.join(OUT, "uptime", "textures", "gui"), exist_ok=True)
    floor_tile().save(os.path.join(OUT, "uptime", "textures", "gui", "quest_floor.png"), optimize=True)
    print(f"questbook theme: {len(THEME)} theme values and the floor in {os.path.relpath(OUT, HERE)}")


if __name__ == "__main__":
    sys.exit(main())
