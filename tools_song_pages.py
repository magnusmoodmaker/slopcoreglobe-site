#!/usr/bin/env python3
"""Builds static song pages for https://slopcoreglobe.com/s/<status id>.

GitHub Pages cannot run server code, so each library song gets its own
HTML page (with Open Graph tags) and a 1200x630 preview image, generated
from the public slop_feed RPC with the public anon key the app ships.
Re-run this before a deploy so new songs get a page.
"""
import html
import io
import json
import math
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).parent
OUT = ROOT / "public" / "s"
SUPABASE = "https://bealrftyrydunngbrawz.supabase.co"
ANON = json.loads(Path("/workspace/sg-share/dart_defines/supabase_public.json").read_text())["SUPABASE_ANON_KEY"]
FONT_B = "/usr/share/fonts/truetype/sand-box/google/Barlow/Barlow-Bold.ttf"
FONT_SB = "/usr/share/fonts/truetype/sand-box/google/Barlow/Barlow-SemiBold.ttf"
FONT_M = "/usr/share/fonts/truetype/sand-box/google/Barlow/Barlow-Medium.ttf"


def feed():
    req = urllib.request.Request(
        SUPABASE + "/rest/v1/rpc/slop_feed",
        data=json.dumps({"p_filter": "all", "p_offset": 0, "p_limit": 200}).encode(),
        headers={
            "apikey": ANON,
            "Authorization": "Bearer " + ANON,
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)["cards"]


def title_of(c):
    song = (c.get("song") or "").strip()
    if song:
        return song
    t = (c.get("title") or "").strip()
    return t or "Slopcore song"


def handle_of(c):
    h = (c.get("creator") or "").strip().lstrip("@")
    return h or "creator"


def fetch_image(url):
    if not url:
        return None
    try:
        with urllib.request.urlopen(url, timeout=40) as r:
            return Image.open(io.BytesIO(r.read())).convert("RGB")
    except Exception as e:
        print("still failed", url, e)
        return None


def cover_square(im, side):
    w, h = im.size
    scale = max(side / w, side / h)
    nw, nh = max(side, int(w * scale) + 1), max(side, int(h * scale) + 1)
    im = im.resize((nw, nh), Image.Resampling.LANCZOS)
    left = (nw - side) // 2
    top = max(0, (nh - side) // 2 - side // 12)
    return im.crop((left, top, left + side, top + side))


def og_image(card, dest):
    W, H = 1200, 630
    bg = Image.new("RGB", (W, H), (8, 7, 12))
    px = bg.load()
    for y in range(H):
        for x in range(0, W, 2):
            # soft pink left, cyan right
            dl = max(0.0, 1 - math.hypot(x - 280, y - 330) / 560)
            dr = max(0.0, 1 - math.hypot(x - 1000, y - 160) / 500)
            r = 8 + 48 * dl * dl + 8 * dr * dr
            g = 7 + 12 * dl * dl + 32 * dr * dr
            b = 12 + 28 * dl * dl + 36 * dr * dr
            px[x, y] = (int(r), int(g), int(b))
            if x + 1 < W:
                px[x + 1, y] = px[x, y]
    img = bg.convert("RGBA")
    diam = 430
    cx, cy = 312, 316
    ring_r = diam // 2
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for k, alpha in [(46, 28), (32, 40), (20, 55), (10, 70)]:
        gd.ellipse((cx - ring_r - k, cy - ring_r - k, cx + ring_r + k, cy + ring_r + k), outline=(255, 196, 64, alpha), width=8)
    img = Image.alpha_composite(img, glow.filter(ImageFilter.GaussianBlur(10)))

    still = fetch_image(card.get("still_url"))
    if still is None:
        portrait = Image.new("RGB", (diam, diam), (20, 16, 24))
    else:
        portrait = cover_square(still, diam)
    mask = Image.new("L", (diam, diam), 0)
    ImageDraw.Draw(mask).ellipse((2, 2, diam - 3, diam - 3), fill=255)
    img.paste(portrait, (cx - diam // 2, cy - diam // 2), mask)

    ring = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rd = ImageDraw.Draw(ring)
    for i in range(72):
        ang = 2 * math.pi * i / 72
        x1 = cx + (ring_r + 10) * math.cos(ang)
        y1 = cy + (ring_r + 10) * math.sin(ang)
        x2 = cx + (ring_r + 22) * math.cos(ang)
        y2 = cy + (ring_r + 22) * math.sin(ang)
        rd.line((x1, y1, x2, y2), fill=(255, 206, 78, 230), width=3)
    rd.ellipse((cx - ring_r - 8, cy - ring_r - 8, cx + ring_r + 8, cy + ring_r + 8), outline=(255, 198, 64, 255), width=5)
    rd.ellipse((cx - ring_r - 2, cy - ring_r - 2, cx + ring_r + 2, cy + ring_r + 2), outline=(230, 236, 242, 240), width=4)
    img = Image.alpha_composite(img, ring)

    draw = ImageDraw.Draw(img)
    badge_font = ImageFont.truetype(FONT_SB, 22)
    badge = "FEATURED IN SLOPCORE GLOBE"
    bb = draw.textbbox((0, 0), badge, font=badge_font)
    bw, bh = bb[2] - bb[0], bb[3] - bb[1]
    bx, by = 640, 108
    badge_w, badge_h = bw + 44, bh + 28
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(layer).rounded_rectangle((bx, by, bx + badge_w, by + badge_h), radius=badge_h // 2, fill=(18, 12, 22, 210), outline=(255, 92, 176, 230), width=2)
    img = Image.alpha_composite(img, layer)
    draw = ImageDraw.Draw(img)
    draw.text((bx + 22 - bb[0], by + 12 - bb[1]), badge, font=badge_font, fill=(255, 214, 120, 255))

    title = title_of(card)
    size = 64
    font = ImageFont.truetype(FONT_B, size)
    max_w = 510
    words = title.split()
    lines = []
    cur = ""
    for w in words:
        trial = w if not cur else cur + " " + w
        tb = draw.textbbox((0, 0), trial, font=font)
        if tb[2] - tb[0] <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    while len(lines) > 3 and size > 32:
        size -= 4
        font = ImageFont.truetype(FONT_B, size)
        lines = []
        cur = ""
        for w in words:
            trial = w if not cur else cur + " " + w
            tb = draw.textbbox((0, 0), trial, font=font)
            if tb[2] - tb[0] <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    y = 200
    for line in lines:
        draw.text((640, y), line, font=font, fill=(255, 248, 240, 255))
        y += int(size * 1.15)
    y += 8
    for i in range(300):
        t = i / 299
        col = (int(255 * (1 - t) + 60 * t), int(80 * (1 - t) + 210 * t), int(170 * (1 - t) + 230 * t), 230)
        draw.line((640 + i, y, 640 + i, y + 3), fill=col)
    handle = handle_of(card)
    draw.text((640, y + 22), "by @" + handle, font=ImageFont.truetype(FONT_M, 38), fill=(120, 230, 240, 255))
    draw.text((640, y + 76), "Credit stays with the original post on X", font=ImageFont.truetype(FONT_M, 24), fill=(196, 190, 200, 255))
    dest.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(dest, "PNG", optimize=True)


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — by @{handle} · Featured on Slopcore Globe</title>
<meta name="description" content="{title} by @{handle}, featured in Slopcore Globe. Watch the original post on X.">
<link rel="canonical" href="https://slopcoreglobe.com/s/{id}">
<meta name="theme-color" content="#07070c">
<meta name="color-scheme" content="dark">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Slopcore Globe">
<meta property="og:title" content="{title} — by @{handle} · Featured on Slopcore Globe">
<meta property="og:description" content="{title} by @{handle}, featured in Slopcore Globe.">
<meta property="og:url" content="https://slopcoreglobe.com/s/{id}">
<meta property="og:image" content="https://slopcoreglobe.com/s/{id}/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{title} by @{handle}, featured in Slopcore Globe">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title} — by @{handle} · Featured on Slopcore Globe">
<meta name="twitter:description" content="{title} by @{handle}, featured in Slopcore Globe.">
<meta name="twitter:image" content="https://slopcoreglobe.com/s/{id}/og.png">
<link rel="icon" href="/favicon.ico" sizes="any">
<style>
  :root {{ color-scheme: dark; }}
  body {{ margin: 0; background: #07070c; color: #f7f3ee; font-family: Barlow, system-ui, sans-serif; }}
  main {{ max-width: 760px; margin: 0 auto; padding: 28px 18px 48px; }}
  img.card {{ width: 100%; height: auto; border-radius: 18px; display: block; }}
  h1 {{ font-size: 1.7rem; margin: 22px 0 6px; }}
  .by {{ color: #78e6f0; margin: 0 0 18px; }}
  .note {{ color: #c4bec8; line-height: 1.45; }}
  a.button {{ display: inline-block; margin: 8px 10px 8px 0; padding: 12px 18px; border-radius: 999px; text-decoration: none; }}
  a.x {{ background: #fff; color: #111; }}
  a.home {{ border: 1px solid #ff5cb0; color: #ffd678; }}
</style>
</head>
<body>
<main>
  <img class="card" src="/s/{id}/og.png" width="1200" height="630" alt="{title} by @{handle}, featured in Slopcore Globe">
  <h1>{title}</h1>
  <p class="by">by @{handle}</p>
  <p><a class="button x" rel="noopener" href="{xurl}">Watch the original post on X</a>
     <a class="button home" href="/">About Slopcore Globe</a></p>
  <p class="note">Slopcore Globe is in testing — ask the person who sent this for an invite.</p>
  <p class="note">Credit stays with <a rel="noopener" href="{xurl}">@{handle} on X</a>.</p>
</main>
</body>
</html>
"""


def main():
    cards = feed()
    OUT.mkdir(parents=True, exist_ok=True)
    n = 0
    for c in cards:
        sid = str(c.get("status_id") or "")
        if not sid.isdigit():
            continue
        folder = OUT / sid
        folder.mkdir(parents=True, exist_ok=True)
        og_image(c, folder / "og.png")
        title = html.escape(title_of(c))
        handle = html.escape(handle_of(c))
        xurl = html.escape(c.get("url") or f"https://x.com/{handle_of(c)}/status/{sid}")
        (folder / "index.html").write_text(PAGE.format(id=sid, title=title, handle=handle, xurl=xurl))
        n += 1
    print("song pages", n)


if __name__ == "__main__":
    main()
