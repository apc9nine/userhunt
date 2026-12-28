#!/usr/bin/env python3
"""Render media/demo.gif — a fake terminal session for the README."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "media" / "demo.gif"

W, H = 760, 470
BG = (13, 17, 23)
BAR = (32, 36, 44)
FG = (220, 223, 228)
DIM = (120, 128, 140)
GREEN = (80, 220, 130)
CYAN = (90, 200, 250)

FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 15)
FONT_B = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 15)


def base_frame():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 30], fill=BAR)
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse([14 + i * 20, 10, 26 + i * 20, 22], fill=c)
    d.text((W // 2, 15), "userhunt — bash", font=FONT, fill=DIM, anchor="mm")
    return img, d


def render():
    frames = []
    cmd = "userhunt torvalds"
    header = "torvalds  —  7/15 sites"
    rows = [
        ("✓", "GitHub", "https://github.com/torvalds", True),
        ("✓", "YouTube", "https://www.youtube.com/@torvalds", True),
        ("✓", "Dev.to", "https://dev.to/torvalds", True),
        ("✓", "SoundCloud", "https://soundcloud.com/torvalds", True),
        ("✓", "Keybase", "https://keybase.io/torvalds", True),
        ("✓", "HackerNews", "https://news.ycombinator.com/user?id=torvalds", True),
        ("✓", "Steam", "https://steamcommunity.com/id/torvalds", True),
        ("✗", "Dribbble", "https://dribbble.com/torvalds", False),
        ("✗", "HuggingFace", "https://huggingface.co/torvalds", False),
        ("✗", "DockerHub", "https://hub.docker.com/u/torvalds", False),
        ("✗", "Substack", "https://torvalds.substack.com/", False),
        ("✗", "Telegram", "https://t.me/torvalds", False),
    ]

    # typed command
    for i in range(4, len(cmd) + 1, 4):
        img, d = base_frame()
        d.text((16, 48), "$", font=FONT_B, fill=GREEN)
        d.text((36, 48), cmd[:i], font=FONT, fill=FG)
        frames.append(img)

    # header appears, then rows one by one
    for n in range(0, len(rows) + 1):
        img, d = base_frame()
        d.text((16, 48), "$", font=FONT_B, fill=GREEN)
        d.text((36, 48), cmd, font=FONT, fill=FG)
        if n >= 1:
            d.text((16, 84), header, font=FONT_B, fill=FG)
        y = 112
        for sym, site, url, ok in rows[:n]:
            d.text((20, y), sym, font=FONT_B, fill=GREEN if ok else (200, 90, 90))
            d.text((44, y), site, font=FONT, fill=FG)
            d.text((44 + 110, y), url, font=FONT, fill=DIM)
            y += 24
        frames.append(img)
        frames.append(img)

    frames = [f.convert("P", palette=Image.ADAPTIVE) for f in frames]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    frames[0].save(OUT, save_all=True, append_images=frames[1:], duration=110, loop=0, optimize=True)
    print(f"wrote {OUT} ({OUT.stat().st_size / 1024:.1f} KB, {len(frames)} frames)")


if __name__ == "__main__":
    render()
