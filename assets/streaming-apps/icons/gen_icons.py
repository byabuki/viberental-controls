"""Generate six streaming app icons as 512x512 PNGs."""
import math
from PIL import Image, ImageDraw

SIZE = 512
CORNER = 80  # rounded-rect corner radius


def new_canvas(bg):
    img = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # rounded background
    draw.rounded_rectangle([0, 0, SIZE - 1, SIZE - 1], radius=CORNER, fill=bg)
    return img, draw


def save(img, name):
    img.save(f"/Users/brian/workplace/pcon/assets/streaming-apps/{name}.png")
    print(f"  saved {name}.png")


# ── 1. FlickHouse — movie streaming ─────────────────────────────────────────
# Deep navy bg, crimson play triangle, white film-strip ticks along sides
def make_flickhouse():
    img, d = new_canvas((15, 20, 50))          # deep navy
    # large play triangle (crimson)
    cx, cy = SIZE // 2 + 16, SIZE // 2
    r = 160
    pts = [
        (cx - r // 2, cy - int(r * 0.87)),
        (cx - r // 2, cy + int(r * 0.87)),
        (cx + r,      cy),
    ]
    d.polygon(pts, fill=(210, 30, 45))         # crimson
    # film-strip notches along top and bottom edges (white)
    notch_w, notch_h, gap = 28, 18, 48
    for x in range(60, SIZE - 60, gap):
        d.rounded_rectangle([x, 22, x + notch_w, 22 + notch_h], radius=4, fill=(255, 255, 255))
        d.rounded_rectangle([x, SIZE - 22 - notch_h, x + notch_w, SIZE - 22], radius=4, fill=(255, 255, 255))
    save(img, "flickhouse")


# ── 2. GigaPlay — gaming content ─────────────────────────────────────────────
# Black bg, electric-green controller silhouette, white button dots
def make_gigaplay():
    img, d = new_canvas((12, 12, 12))          # near-black
    green = (0, 230, 80)
    white = (255, 255, 255)
    cx, cy = SIZE // 2, SIZE // 2 + 10

    # controller body — two overlapping ellipses
    bw, bh = 280, 140
    d.ellipse([cx - bw // 2, cy - bh // 2, cx + bw // 2, cy + bh // 2], fill=green)

    # left grip
    d.ellipse([cx - bw // 2 - 30, cy - 10, cx - bw // 2 + 70, cy + 100], fill=green)
    # right grip
    d.ellipse([cx + bw // 2 - 70, cy - 10, cx + bw // 2 + 30, cy + 100], fill=green)

    # d-pad cross (left side) — white
    cr = 14
    for dx, dy in [(-cr * 2, 0), (cr * 2, 0), (0, -cr * 2), (0, cr * 2), (0, 0)]:
        d.ellipse([cx - 80 + dx - cr, cy + dy - cr, cx - 80 + dx + cr, cy + dy + cr], fill=white)

    # ABXY dots (right side) — white
    for dx, dy in [(-cr * 2, 0), (cr * 2, 0), (0, -cr * 2), (0, cr * 2)]:
        d.ellipse([cx + 80 + dx - cr, cy + dy - cr, cx + 80 + dx + cr, cy + dy + cr], fill=white)

    save(img, "gigaplay")


# ── 3. WaveCast — live streaming ─────────────────────────────────────────────
# Deep violet bg, white broadcast tower, hot-pink signal arcs on each side
def make_wavecast():
    img, d = new_canvas((45, 10, 95))           # deep violet
    white = (255, 255, 255)
    pink  = (255, 50, 160)
    cx, cy = SIZE // 2, SIZE // 2

    # --- broadcast tower ---
    # tall thin mast
    mast_w = 14
    mast_top = cy - 150
    mast_bot = cy + 110
    d.rectangle([cx - mast_w // 2, mast_top, cx + mast_w // 2, mast_bot], fill=white)

    # three crossbars getting narrower toward the top
    for i, (bar_w, y_off) in enumerate([(110, 60), (70, 10), (36, -40)]):
        bh = 12
        d.rectangle([cx - bar_w // 2, cy + y_off - bh // 2,
                     cx + bar_w // 2, cy + y_off + bh // 2], fill=white)

    # legs splaying out at the base
    d.polygon([
        (cx - mast_w // 2, mast_bot),
        (cx - 80, mast_bot + 50),
        (cx - 80 - 14, mast_bot + 50),
        (cx - mast_w // 2, mast_bot - 10),
    ], fill=white)
    d.polygon([
        (cx + mast_w // 2, mast_bot),
        (cx + 80, mast_bot + 50),
        (cx + 80 + 14, mast_bot + 50),
        (cx + mast_w // 2, mast_bot - 10),
    ], fill=white)

    # --- signal arcs left & right of the tower tip ---
    line_w = 16
    for i, r in enumerate([55, 95, 135]):
        alpha = 255 - i * 55
        for side, start, end in [(-1, 160, 230), (1, 310, 380)]:
            arc_img = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
            arc_d   = ImageDraw.Draw(arc_img)
            arc_d.arc(
                [cx - r, mast_top - r + 10, cx + r, mast_top + r + 10],
                start=start, end=end,
                fill=(*pink, alpha),
                width=line_w,
            )
            img = Image.alpha_composite(img, arc_img)

    # small pink dot at tower tip
    tip_r = 14
    d2 = ImageDraw.Draw(img)
    d2.ellipse([cx - tip_r, mast_top - tip_r, cx + tip_r, mast_top + tip_r], fill=pink)
    save(img, "wavecast")


# ── 4. NovaSeries — TV shows / series ────────────────────────────────────────
# Dark purple bg, stylised TV screen outline (teal), white antenna lines
def make_novaseries():
    img, d = new_canvas((28, 10, 55))          # dark purple
    teal = (0, 200, 180)
    white = (255, 255, 255)
    cx, cy = SIZE // 2, SIZE // 2 + 20
    sw, sh = 280, 200

    # screen outline (rounded rect)
    d.rounded_rectangle(
        [cx - sw // 2, cy - sh // 2, cx + sw // 2, cy + sh // 2],
        radius=22, outline=teal, width=12,
    )
    # screen inner highlight lines
    for y_off in [-30, 0, 30]:
        d.line(
            [cx - sw // 2 + 30, cy + y_off, cx + sw // 2 - 30, cy + y_off],
            fill=(*teal, 120), width=6,
        )
    # stand
    d.rectangle([cx - 20, cy + sh // 2 + 2, cx + 20, cy + sh // 2 + 40], fill=teal)
    d.rectangle([cx - 55, cy + sh // 2 + 38, cx + 55, cy + sh // 2 + 55], fill=teal)
    # antennae
    d.line([cx, cy - sh // 2 - 2, cx - 55, cy - sh // 2 - 80], fill=white, width=8)
    d.line([cx, cy - sh // 2 - 2, cx + 55, cy - sh // 2 - 80], fill=white, width=8)
    save(img, "novaseries")


# ── 5. BlitzArena — esports / competitive gaming ─────────────────────────────
# Dark charcoal bg, golden trophy, orange accent star burst
def make_blitzarena():
    img, d = new_canvas((18, 18, 24))          # dark charcoal
    gold = (255, 195, 0)
    orange = (255, 100, 0)
    cx, cy = SIZE // 2, SIZE // 2

    # star burst (8-point) behind trophy
    pts = []
    spokes = 8
    for i in range(spokes * 2):
        angle = math.radians(i * 180 / spokes - 90)
        r = 200 if i % 2 == 0 else 130
        pts.append((cx + r * math.cos(angle), cy + r * math.sin(angle)))
    d.polygon(pts, fill=orange)

    # trophy cup
    tw, th = 160, 130
    tx, ty = cx - tw // 2, cy - th // 2 - 20
    d.ellipse([tx, ty, tx + tw, ty + th], fill=gold)
    # cut out bottom of ellipse to make cup shape
    d.rectangle([tx, ty + th // 2, tx + tw, ty + th + 10], fill=(18, 18, 24))
    # base stem
    d.rectangle([cx - 18, ty + th - 10, cx + 18, ty + th + 50], fill=gold)
    d.rectangle([cx - 55, ty + th + 48, cx + 55, ty + th + 68], fill=gold)
    # handles
    d.arc([tx - 32, ty + 20, tx + 32, ty + 90], start=90, end=270, fill=gold, width=14)
    d.arc([tx + tw - 32, ty + 20, tx + tw + 32, ty + 90], start=270, end=90, fill=gold, width=14)

    save(img, "blitzarena")


# ── 6. PolarMax — documentary / nature / chill ───────────────────────────────
# Icy white bg, deep-blue mountain silhouette, sky-blue aurora band
def make_polarmax():
    img, d = new_canvas((230, 240, 255))       # icy white
    deep_blue = (20, 50, 120)
    sky_blue = (80, 180, 255)

    # aurora band
    d.ellipse([-60, 150, SIZE + 60, 350], fill=(*sky_blue, 180))

    # mountain silhouette
    peaks = [
        (0, SIZE),
        (60, 280),
        (130, 340),
        (200, 200),
        (290, 310),
        (370, 185),
        (430, 270),
        (SIZE, 310),
        (SIZE, SIZE),
    ]
    d.polygon(peaks, fill=deep_blue)
    save(img, "polarmax")


print("Generating icons...")
make_flickhouse()
make_gigaplay()
make_wavecast()
make_novaseries()
make_blitzarena()
make_polarmax()
print("Done.")
