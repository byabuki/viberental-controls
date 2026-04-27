#!/usr/bin/env python3
"""Generate badges + preview images for 10 featured content items, then write content.json."""
import json, math, os, random
from PIL import Image, ImageDraw, ImageFont

random.seed(42)

BASE = "/Users/brian/workplace/pcon/assets/featured-content"
for sub in ["badges", "previews"]:
    os.makedirs(f"{BASE}/{sub}", exist_ok=True)

BS = 512          # badge square size
PW, PH = 1280, 720
ROUND = 72

FONTS = [
    "/System/Library/Fonts/Helvetica.ttc",
    "/Library/Fonts/Arial.ttf",
    "/System/Library/Fonts/Arial.ttf",
]

def fnt(size, bold=False):
    for path in FONTS:
        try:
            idx = 1 if bold and path.endswith(".ttc") else 0
            return ImageFont.truetype(path, size, index=idx)
        except:
            pass
    try:    return ImageFont.load_default(size=size)
    except: return ImageFont.load_default()

# ── drawing helpers ───────────────────────────────────────────────────────────

def badge_bg(color):
    img = Image.new("RGBA", (BS, BS), (0, 0, 0, 0))
    ImageDraw.Draw(img).rounded_rectangle([0, 0, BS-1, BS-1], radius=ROUND, fill=color)
    return img

def vgrad(size, top, bot):
    img = Image.new("RGBA", size)
    d = ImageDraw.Draw(img)
    w, h = size
    for y in range(h):
        t = y / h
        c = tuple(int(top[i] + (bot[i]-top[i])*t) for i in range(3)) + (255,)
        d.line([(0, y), (w, y)], fill=c)
    return img

def star_layer(size, n=300, seed=1):
    rng = random.Random(seed)
    img = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    w, h = size
    for _ in range(n):
        x, y = rng.randint(0, w-1), rng.randint(0, h-1)
        r = rng.choice([0, 0, 0, 1, 1, 2])
        a = rng.randint(100, 255)
        d.ellipse([x-r, y-r, x+r, y+r], fill=(255, 255, 255, a))
    return img

def glow_layer(size, cx, cy, radius, color, alpha=0.5):
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    steps = 28
    for i in range(steps, 0, -1):
        r = int(radius * i / steps)
        a = int(255 * alpha * ((steps - i) / steps) ** 1.5)
        d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=(*color, a))
    return layer

def fade_bottom(size, strength=0.82, start_frac=0.42):
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    w, h = size
    s = int(h * start_frac)
    for y in range(s, h):
        t = (y - s) / (h - s)
        a = int(255 * strength * t ** 2)
        d.line([(0, y), (w, y)], fill=(0, 0, 0, a))
    return layer

def comp(*layers):
    base = layers[0].convert("RGBA")
    for layer in layers[1:]:
        base = Image.alpha_composite(base, layer.convert("RGBA"))
    return base

def add_text(img, title, tag=None, tsz=76, ssz=32, tc=(255, 255, 255), sc=(210, 210, 210)):
    d = ImageDraw.Draw(img)
    w, h = img.size
    tf = fnt(tsz, bold=True)
    bb = d.textbbox((0, 0), title, font=tf)
    tx = (w - (bb[2]-bb[0])) // 2
    ty = h - (148 if tag else 115)
    for ox, oy in [(3, 3), (2, 2), (1, 1)]:
        d.text((tx+ox, ty+oy), title, font=tf, fill=(0, 0, 0, 150))
    d.text((tx, ty), title, font=tf, fill=tc)
    if tag:
        sf = fnt(ssz)
        sb = d.textbbox((0, 0), tag, font=sf)
        sx = (w - (sb[2]-sb[0])) // 2
        d.text((sx, ty+tsz+12), tag, font=sf, fill=sc)

def save_badge(img, slug):
    img.convert("RGBA").save(f"{BASE}/badges/{slug}.png")
    print(f"  badge   {slug}")
    return f"assets/featured-content/badges/{slug}.png"

def save_preview(img, slug):
    img.convert("RGB").save(f"{BASE}/previews/{slug}.png")
    print(f"  preview {slug}")
    return f"assets/featured-content/previews/{slug}.png"

# ── 1. Iron Meridian — TV show, sci-fi space opera ───────────────────────────
def iron_meridian():
    slug = "iron-meridian"
    BLUE = (50, 130, 255)

    # badge: deep navy globe/meridian lines, white star
    b = badge_bg((6, 10, 30))
    d = ImageDraw.Draw(b)
    cx = cy = BS // 2
    for a in range(0, 180, 20):
        rad = math.radians(a)
        x1 = int(cx + 210*math.cos(rad)); y1 = int(cy + 210*math.sin(rad))
        d.line([(x1,y1),(2*cx-x1, 2*cy-y1)], fill=(*BLUE, 100), width=2)
    d.ellipse([cx-210, cy-210, cx+210, cy+210], outline=BLUE, width=5)
    d.ellipse([cx-140, cy-140, cx+140, cy+140], outline=(*BLUE, 140), width=3)
    for a in range(0, 360, 45):
        rad = math.radians(a)
        length = 88 if a % 90 == 0 else 52
        d.line([(cx, cy), (cx+int(length*math.cos(rad)), cy+int(length*math.sin(rad)))],
               fill=(255,255,255, 200 if a%90==0 else 130),
               width=3 if a%90==0 else 1)
    d.ellipse([cx-22, cy-22, cx+22, cy+22], fill=(255, 255, 255))
    badge_p = save_badge(b, slug)

    # preview: deep space, purple/blue nebula, massive ship silhouette
    base = comp(
        vgrad((PW,PH), (2,3,18), (8,2,28)),
        star_layer((PW,PH), 500, seed=10),
        glow_layer((PW,PH), int(PW*.72), PH//3, 420, (60,18,170), 0.42),
        glow_layer((PW,PH), int(PW*.28), int(PH*.62), 280, (18,50,210), 0.32),
    )
    d2 = ImageDraw.Draw(base)
    hx, hy = PW//2, PH//2 - 55
    d2.ellipse([hx-320,hy-30,hx+320,hy+30], fill=(10,14,36))
    d2.ellipse([hx-55,hy-68,hx+55,hy+14], fill=(10,14,36))
    d2.polygon([(hx-310,hy-6),(hx-520,hy+92),(hx-190,hy+22)], fill=(10,14,36))
    d2.polygon([(hx+310,hy-6),(hx+520,hy+92),(hx+190,hy+22)], fill=(10,14,36))
    base = comp(base,
        glow_layer((PW,PH), hx-296, hy+32, 58, (70,150,255), 0.95),
        glow_layer((PW,PH), hx-258, hy+32, 48, (70,150,255), 0.85),
        glow_layer((PW,PH), hx+258, hy+32, 48, (70,150,255), 0.85),
        glow_layer((PW,PH), hx+296, hy+32, 58, (70,150,255), 0.95),
        fade_bottom((PW,PH)),
    )
    add_text(base, "IRON MERIDIAN", "A New Frontier. An Ancient War.")
    return {"badge": badge_p, "preview": save_preview(base, slug),
            "title": "Iron Meridian",
            "description": "A deep-space naval drama following the crew of a generation ship caught between two warring interstellar factions."}

# ── 2. The Hollow Crown — TV show, political drama ───────────────────────────
def hollow_crown():
    slug = "hollow-crown"
    GOLD = (210, 170, 50)
    CRIMSON = (155, 18, 32)

    # badge: deep crimson bg, gold crown
    b = badge_bg((20, 5, 10))
    d = ImageDraw.Draw(b)
    cx = cy = BS // 2
    crown = [
        (cx-170,cy+100),(cx-170,cy-20),
        (cx-115,cy-82),(cx-58,cy-18),
        (cx,    cy-115),
        (cx+58, cy-18),(cx+115,cy-82),
        (cx+170,cy-20),(cx+170,cy+100),
    ]
    d.polygon(crown, fill=GOLD)
    for px, py in [(cx-115,cy-84),(cx,cy-117),(cx+115,cy-84)]:
        d.ellipse([px-14,py-14,px+14,py+14], fill=CRIMSON)
    badge_p = save_badge(b, slug)

    # preview: dark stone hall, columns, spotlight, throne
    base = vgrad((PW,PH), (5,3,8), (22,14,28))
    d2 = ImageDraw.Draw(base)
    COL = (28,18,36)
    for colx in [110,290,PW-290,PW-110]:
        d2.rectangle([colx-28,0,colx+28,PH], fill=COL)
        d2.ellipse([colx-38,PH-90,colx+38,PH+14], fill=COL)
        d2.ellipse([colx-32,-22,colx+32,58], fill=COL)
    beam = Image.new("RGBA",(PW,PH),(0,0,0,0))
    ImageDraw.Draw(beam).polygon(
        [(PW//2-42,0),(PW//2+42,0),(PW//2+185,PH),(PW//2-185,PH)],
        fill=(255,240,180,28))
    THRONE = (14,9,20)
    d2.rectangle([PW//2-72,PH-360,PW//2+72,PH], fill=THRONE)
    d2.rectangle([PW//2-72,PH-520,PW//2+72,PH-360], fill=THRONE)
    for fx in [PW//2-72,PW//2-22,PW//2+22,PW//2+72]:
        d2.polygon([(fx-16,PH-520),(fx+16,PH-520),(fx,PH-578)], fill=THRONE)
    d2.rectangle([PW//2-105,PH-390,PW//2-72,PH-358], fill=THRONE)
    d2.rectangle([PW//2+72, PH-390,PW//2+105,PH-358], fill=THRONE)
    base = comp(base, beam,
        glow_layer((PW,PH), PW//2, PH-420, 130, (210,170,50), 0.22),
        fade_bottom((PW,PH), 0.78),
    )
    add_text(base, "THE HOLLOW CROWN", "Power is not inherited. It is seized.",
             tc=(210,170,50), sc=(180,150,80))
    return {"badge": badge_p, "preview": save_preview(base, slug),
            "title": "The Hollow Crown",
            "description": "A ruthless political drama set in a crumbling monarchy, where every alliance is temporary and every throne has a price."}

# ── 3. Ember Falls — TV show, mystery drama ───────────────────────────────────
def ember_falls():
    slug = "ember-falls"
    ORANGE = (255, 110, 30)

    # badge: dark forest green, glowing teardrop ember
    b = badge_bg((8, 20, 12))
    glow = glow_layer((BS,BS), BS//2, BS//2+20, 170, (255,70,0), 0.52)
    b = Image.alpha_composite(b, glow)
    d = ImageDraw.Draw(b)
    cx = cy = BS//2
    d.ellipse([cx-58,cy-60,cx+58,cy+78], fill=ORANGE)
    d.polygon([(cx-32,cy-58),(cx+32,cy-58),(cx,cy-138)], fill=ORANGE)
    d.ellipse([cx-26,cy-22,cx+26,cy+44], fill=(255,215,95))
    d.ellipse([cx-10,cy-5,cx+10,cy+20], fill=(255,252,220))
    badge_p = save_badge(b, slug)

    # preview: conifer forest silhouette against amber dusk sky, falling embers
    base = comp(
        vgrad((PW,PH), (22,8,5), (200,88,18)),
        glow_layer((PW,PH), PW//2, 0, 520, (215,115,18), 0.38),
    )
    d2 = ImageDraw.Draw(base)
    hill = [(0,PH)] + [(x, int(PH*.6-75*abs(math.sin(x/210)))) for x in range(0,PW+1,10)] + [(PW,PH)]
    d2.polygon(hill, fill=(14,38,18))
    rng = random.Random(7)
    for _ in range(130):
        tx = rng.randint(0, PW)
        th = rng.randint(75, 190)
        tw = rng.randint(16, 38)
        ty = int(PH*.76)
        d2.polygon([(tx,ty-th),(tx-tw//2,ty),(tx+tw//2,ty)], fill=(7,23,11))
    d2.rectangle([0,int(PH*.76),PW,PH], fill=(7,23,11))
    rng2 = random.Random(99)
    ember_layer = Image.new("RGBA",(PW,PH),(0,0,0,0))
    de = ImageDraw.Draw(ember_layer)
    for _ in range(90):
        ex = rng2.randint(30, PW-30)
        ey = rng2.randint(80, int(PH*.72))
        er = rng2.randint(2,6)
        ea = rng2.randint(150, 255)
        de.ellipse([ex-er,ey-er,ex+er,ey+er], fill=(*ORANGE,ea))
    base = comp(base, ember_layer, fade_bottom((PW,PH), 0.72))
    add_text(base, "EMBER FALLS", "Some fires never die.", tc=(255,198,95))
    return {"badge": badge_p, "preview": save_preview(base, slug),
            "title": "Ember Falls",
            "description": "A slow-burn mystery series set in a remote logging town, where a local disappearance ignites decades of buried secrets."}

# ── 4. Skybound — animated family movie ──────────────────────────────────────
def skybound():
    slug = "skybound"
    SKY = (80, 170, 255)
    CLOUD = (240, 246, 255)
    GOLD = (255, 200, 40)

    # badge: sky blue, sun with rays, white cloud
    b = badge_bg(SKY)
    d = ImageDraw.Draw(b)
    cx = cy = BS//2
    d.ellipse([cx-82,cy-82,cx+82,cy+82], fill=GOLD)
    for a in range(0, 360, 30):
        rad = math.radians(a)
        d.line([(cx+int(88*math.cos(rad)),cy+int(88*math.sin(rad))),
                (cx+int(128*math.cos(rad)),cy+int(128*math.sin(rad)))],
               fill=(255,220,55), width=7)
    for ox,oy,r in [(-62,82,58),(0,66,72),(62,82,58),(96,95,42),(-96,95,42)]:
        d.ellipse([cx+ox-r,cy+oy-r,cx+ox+r,cy+oy+r], fill=CLOUD)
    badge_p = save_badge(b, slug)

    # preview: bright animated sky, rolling green hills, Pixar-feel
    base = vgrad((PW,PH), (138,210,255), (205,232,255))
    d2 = ImageDraw.Draw(base)
    for (ccx,ccy,sc) in [(190,175,1.4),(600,115,1.0),(960,195,1.2),(1150,135,0.8)]:
        for ox,oy,r in [(-80,20,70),(0,0,90),(80,20,70),(130,30,50),(-130,30,50)]:
            d2.ellipse([ccx+int(ox*sc)-int(r*sc),ccy+int(oy*sc)-int(r*sc),
                        ccx+int(ox*sc)+int(r*sc),ccy+int(oy*sc)+int(r*sc)], fill=CLOUD)
    hill1 = [(0,PH)]+[(x,int(PH*.70+58*math.sin(x/500+1))) for x in range(0,PW+1,8)]+[(PW,PH)]
    d2.polygon(hill1, fill=(58,158,68))
    hill2 = [(0,PH)]+[(x,int(PH*.78+38*math.sin(x/400))) for x in range(0,PW+1,8)]+[(PW,PH)]
    d2.polygon(hill2, fill=(38,128,52))
    hill3 = [(0,PH)]+[(x,int(PH*.84+20*math.sin(x/300+2))) for x in range(0,PW+1,8)]+[(PW,PH)]
    d2.polygon(hill3, fill=(28,98,38))
    base = comp(base,
        glow_layer((PW,PH), int(PW*.14), int(PH*.12), 210, (255,238,90), 0.38),
        fade_bottom((PW,PH), 0.52),
    )
    add_text(base, "SKYBOUND", "The sky is only the beginning.",
             tc=(255,252,195), sc=(255,240,155))
    return {"badge": badge_p, "preview": save_preview(base, slug),
            "title": "Skybound",
            "description": "An animated adventure following a young inventor and her mechanical bird as they navigate a world of floating islands above the clouds."}

# ── 5. Fracture Point — action thriller movie ────────────────────────────────
def fracture_point():
    slug = "fracture-point"
    RED = (218, 38, 28)

    # badge: near-black, red crack lines from center
    b = badge_bg((10, 8, 10))
    d = ImageDraw.Draw(b)
    cx = cy = BS//2
    rng = random.Random(3)
    ends = [(cx+185,cy-118),(cx+215,cy+58),(cx+78,cy+205),
            (cx-162,cy+182),(cx-215,cy+22),(cx-180,cy-142),
            (cx-48,cy-215),(cx+122,cy-182)]
    for ex,ey in ends:
        d.line([(cx,cy),(ex,ey)], fill=(*RED,220), width=3)
        mx,my = (cx+ex)//2,(cy+ey)//2
        d.line([(mx,my),(ex+rng.randint(-55,55),ey+rng.randint(-55,55))],
               fill=(*RED,140), width=2)
    d.ellipse([cx-15,cy-15,cx+15,cy+15], fill=RED)
    badge_p = save_badge(b, slug)

    # preview: city at night, orange explosion glow on horizon
    base = comp(
        vgrad((PW,PH), (4,4,18), (12,7,28)),
        glow_layer((PW,PH), int(PW*.66), PH, 430, (215,75,8), 0.65),
        glow_layer((PW,PH), int(PW*.66), PH, 210, (255,195,45), 0.42),
    )
    d2 = ImageDraw.Draw(base)
    horizon = int(PH*.54)
    rng1 = random.Random(21)
    # background buildings with lit windows
    x = 0
    while x < PW:
        w2 = rng1.randint(40,100); h2 = rng1.randint(60,225)
        d2.rectangle([x,horizon-h2,x+w2,horizon], fill=(17,14,26))
        for wy in range(horizon-h2+10, horizon-10, 20):
            for wx in range(x+7, x+w2-7, 14):
                if rng1.random() > 0.48:
                    wc = rng1.choice([(255,220,120),(200,220,255),(255,255,200)])
                    d2.rectangle([wx,wy,wx+6,wy+8], fill=(*wc,rng1.randint(110,210)))
        x += w2 + rng1.randint(4,18)
    # foreground buildings (darker, taller)
    rng2 = random.Random(33)
    x = 0
    while x < PW:
        w3 = rng2.randint(55,130); h3 = rng2.randint(120,360)
        d2.rectangle([x,horizon-h3+55,x+w3,PH], fill=(8,6,14))
        x += w3 + rng2.randint(8,28)
    base = comp(base, fade_bottom((PW,PH), 0.78))
    add_text(base, "FRACTURE POINT", "Trust no one. Question everything.")
    return {"badge": badge_p, "preview": save_preview(base, slug),
            "title": "Fracture Point",
            "description": "A burned intelligence agent unravels a conspiracy that reaches the highest levels of government before it tears the city apart."}

# ── 6. The Last Cartographer — fantasy epic movie ────────────────────────────
def last_cartographer():
    slug = "last-cartographer"
    AMBER = (220, 152, 40)
    BROWN = (78, 44, 14)

    # badge: parchment, detailed compass rose
    b = badge_bg((188, 145, 80))
    d = ImageDraw.Draw(b)
    cx = cy = BS//2
    d.ellipse([cx-205,cy-205,cx+205,cy+205], outline=BROWN, width=4)
    d.ellipse([cx-158,cy-158,cx+158,cy+158], outline=BROWN, width=2)
    for a in range(0, 360, 45):
        rad = math.radians(a)
        long_r = 152 if a%90==0 else 98
        side = 0.28
        pts = [
            (cx+int(long_r*math.cos(rad)), cy+int(long_r*math.sin(rad))),
            (cx+int(45*math.cos(rad+math.pi/2)*side), cy+int(45*math.sin(rad+math.pi/2)*side)),
            (cx, cy),
            (cx+int(45*math.cos(rad-math.pi/2)*side), cy+int(45*math.sin(rad-math.pi/2)*side)),
        ]
        d.polygon(pts, fill=BROWN if a%90==0 else (128,78,28))
    d.ellipse([cx-22,cy-22,cx+22,cy+22], fill=BROWN)
    d.ellipse([cx-10,cy-10,cx+10,cy+10], fill=(215,178,75))
    badge_p = save_badge(b, slug)

    # preview: epic mountain range at golden sunset, layered depth
    base = comp(
        vgrad((PW,PH), (28,18,8), (178,98,18)),
        glow_layer((PW,PH), int(PW*.62), 0, 620, (255,175,38), 0.52),
    )
    d2 = ImageDraw.Draw(base)
    # three mountain layers (far to near, darkening)
    def mountain_range(seed, y_base, peak_height, count, color):
        rng = random.Random(seed)
        pts = [(0, PH)]
        step = PW // count
        xs = list(range(0, PW+step, step))
        for i,x in enumerate(xs):
            jitter = rng.randint(-step//3, step//3)
            h = rng.randint(peak_height//2, peak_height)
            pts.append((x+jitter, y_base - h))
        pts.append((PW, PH))
        d2.polygon(pts, fill=color)
    mountain_range(10, int(PH*.58), 135, 12, (58,38,18))
    mountain_range(20, int(PH*.62), 185, 10, (28,18,8))
    mountain_range(30, int(PH*.72), 155, 8,  (14,9,3))
    base = comp(base, fade_bottom((PW,PH), 0.80))
    add_text(base, "THE LAST CARTOGRAPHER", "Every map hides a secret.",
             tc=(255,222,128), sc=(220,180,90))
    return {"badge": badge_p, "preview": save_preview(base, slug),
            "title": "The Last Cartographer",
            "description": "A world-weary mapmaker discovers that the blank spaces on her charts lead to a civilization that should not exist."}

# ── 7. Void Protocol — tactical FPS game ─────────────────────────────────────
def void_protocol():
    slug = "void-protocol"
    CYAN = (0, 222, 212)

    # badge: near-black, broken-ring cyan crosshair
    b = badge_bg((10, 14, 18))
    d = ImageDraw.Draw(b)
    cx = cy = BS//2
    r_outer = 182
    for start in range(0, 360, 90):
        d.arc([cx-r_outer,cy-r_outer,cx+r_outer,cy+r_outer],
              start=start+10, end=start+80, fill=CYAN, width=6)
    r_inner = 92
    d.ellipse([cx-r_inner,cy-r_inner,cx+r_inner,cy+r_inner], outline=(*CYAN,170), width=3)
    gap = 32
    d.line([(cx-r_outer+14,cy),(cx-gap,cy)], fill=CYAN, width=4)
    d.line([(cx+gap,cy),(cx+r_outer-14,cy)], fill=CYAN, width=4)
    d.line([(cx,cy-r_outer+14),(cx,cy-gap)], fill=CYAN, width=4)
    d.line([(cx,cy+gap),(cx,cy+r_outer-14)], fill=CYAN, width=4)
    for sx,sy in [(-1,-1),(-1,1),(1,-1),(1,1)]:
        bx,by = cx+sx*142, cy+sy*142
        d.line([(bx,by),(bx-sx*32,by)], fill=CYAN, width=4)
        d.line([(bx,by),(bx,by-sy*32)], fill=CYAN, width=4)
    d.ellipse([cx-9,cy-9,cx+9,cy+9], fill=CYAN)
    badge_p = save_badge(b, slug)

    # preview: dark industrial corridor, two operators, overhead cyan lights
    base = vgrad((PW,PH), (5,8,12), (14,18,24))
    d2 = ImageDraw.Draw(base)
    vx, vy = PW//2, int(PH*.44)
    # floor lines
    FLOOR = (18,22,30)
    for fx in range(0, PW+1, 55):
        d2.line([(fx,PH),(vx,vy)], fill=(*FLOOR,180), width=1)
    d2.polygon([(0,PH),(PW,PH),(PW,int(PH*.56)),(0,int(PH*.56))], fill=(14,17,22))
    # wall seams
    for px in range(0, PW, 115):
        d2.rectangle([px,0,px+2,PH], fill=(28,34,44))
    # overhead light strips + glow
    base = comp(base,
        glow_layer((PW,PH), PW//4, 0, 130, (0,155,155), 0.30),
        glow_layer((PW,PH), PW//2, 0, 130, (0,155,155), 0.30),
        glow_layer((PW,PH), 3*PW//4, 0, 130, (0,155,155), 0.30),
    )
    d2 = ImageDraw.Draw(base)
    for lx in [PW//4, PW//2, 3*PW//4]:
        d2.rectangle([lx-42,0,lx+42,9], fill=(195,255,255))
    # operator silhouettes
    def operator(ox, oy, height, right=True):
        d2.rectangle([ox-14,oy-height,ox+14,oy], fill=(7,9,13))
        d2.ellipse([ox-18,oy-height-42,ox+18,oy-height+2], fill=(7,9,13))
        if right:
            d2.rectangle([ox+10,oy-height//2-9,ox+42,oy-height//2], fill=(7,9,13))
        else:
            d2.rectangle([ox-42,oy-height//2-9,ox-10,oy-height//2], fill=(7,9,13))
    operator(int(PW*.30), int(PH*.82), 182, right=True)
    operator(int(PW*.70), int(PH*.82), 178, right=False)
    base = comp(base,
        glow_layer((PW,PH), PW//2, vy, 210, (0,100,100), 0.18),
        fade_bottom((PW,PH), 0.80),
    )
    add_text(base, "VOID PROTOCOL", "Breach. Clear. Execute.", tc=(0,232,222))
    return {"badge": badge_p, "preview": save_preview(base, slug),
            "title": "Void Protocol",
            "description": "A tactical team-based shooter set in a near-future world of covert operations, where precision and coordination determine survival."}

# ── 8. Starfall Drift — space roguelite game ─────────────────────────────────
def starfall_drift():
    slug = "starfall-drift"
    PURPLE = (130, 35, 215)
    PINK   = (255, 55, 155)

    # badge: deep navy, nebula blobs + pixel stars
    b = badge_bg((5, 8, 30))
    b = comp(b,
        glow_layer((BS,BS), BS//2-65, BS//2-45, 188, (110,18,195), 0.52),
        glow_layer((BS,BS), BS//2+52, BS//2+32, 148, (195,28,118), 0.46),
        glow_layer((BS,BS), BS//2+18, BS//2-65, 108, (18,98,255),  0.42),
    )
    d = ImageDraw.Draw(b)
    rng = random.Random(77)
    for _ in range(65):
        sx = rng.randint(48,BS-48); sy = rng.randint(48,BS-48)
        sr = rng.choice([2,2,3,4,5])
        sc = rng.choice([(255,255,255),(255,195,255),(175,175,255),(255,255,175)])
        d.ellipse([sx-sr,sy-sr,sx+sr,sy+sr], fill=sc)
    badge_p = save_badge(b, slug)

    # preview: top-down space combat (FTL-feel), colorful lasers
    base = comp(
        vgrad((PW,PH),(2,2,15),(5,2,22)),
        star_layer((PW,PH), 620, seed=42),
        glow_layer((PW,PH), PW//2,    int(PH*.30), 520, (75,8,175),  0.36),
        glow_layer((PW,PH), int(PW*.2),int(PH*.72), 310, (172,18,98), 0.30),
    )
    d2 = ImageDraw.Draw(base)

    def ship(cx2,cy2,scale,color,angle=0):
        pts0 = [(0,-int(42*scale)),(int(22*scale),int(32*scale)),
                (int(9*scale),int(16*scale)),(-int(9*scale),int(16*scale)),
                (-int(22*scale),int(32*scale))]
        def rot(p):
            dx,dy = p; rad = math.radians(angle)
            return (cx2+int(dx*math.cos(rad)-dy*math.sin(rad)),
                    cy2+int(dx*math.sin(rad)+dy*math.cos(rad)))
        d2.polygon([rot(p) for p in pts0], fill=color)

    ship(PW//2-85,int(PH*.62),1.45,(175,210,255))
    ship(int(PW*.30),int(PH*.20),0.92,(255,78,78),158)
    ship(int(PW*.60),int(PH*.14),1.02,(255,98,58),202)
    ship(int(PW*.76),int(PH*.32),0.82,(198,58,98),182)

    # laser beams
    d2.line([(PW//2-85,int(PH*.62)-30),(int(PW*.30),int(PH*.20))], fill=(70,255,255,195), width=3)
    d2.line([(PW//2-85,int(PH*.62)-30),(int(PW*.60),int(PH*.14))], fill=(70,255,195,178), width=2)

    base = comp(base,
        glow_layer((PW,PH), int(PW*.30),int(PH*.20), 75, (255,145,45), 0.75),
        fade_bottom((PW,PH), 0.80),
    )
    add_text(base, "STARFALL DRIFT", "Every run is your last. Until it isn't.",
             tc=(198,148,255))
    return {"badge": badge_p, "preview": save_preview(base, slug),
            "title": "Starfall Drift",
            "description": "A roguelite space strategy game where you manage a desperate crew across a procedurally generated galaxy, making life-or-death decisions under fire."}

# ── 9. Crimson Harvest — survival horror game ────────────────────────────────
def crimson_harvest():
    slug = "crimson-harvest"
    BLOOD = (178, 18, 18)

    # badge: black, blood-red crescent moon, wheat stalks
    b = badge_bg((5, 5, 5))
    b = comp(b, glow_layer((BS,BS), BS//2-22,BS//2-62, 205, (175,0,0), 0.42))
    d = ImageDraw.Draw(b)
    cx = cy = BS//2
    moon_r = 132
    d.ellipse([cx-22-moon_r,cy-62-moon_r,cx-22+moon_r,cy-62+moon_r], fill=BLOOD)
    d.ellipse([cx+32-moon_r,cy-92-moon_r,cx+32+moon_r,cy-92+moon_r], fill=(5,5,5))
    rng = random.Random(55)
    for _ in range(42):
        wx = rng.randint(58, BS-58)
        wh = rng.randint(115, 205)
        d.line([(wx,BS-58),(wx+rng.randint(-4,4),BS-58-wh)], fill=(98,68,18), width=3)
        d.ellipse([wx-9,BS-60-wh-16,wx+9,BS-60-wh+6], fill=(128,88,24))
    badge_p = save_badge(b, slug)

    # preview: flat dark fields, massive blood-red moon, lone figure
    base = comp(
        vgrad((PW,PH),(3,1,1),(14,3,3)),
        glow_layer((PW,PH),int(PW*.66),int(PH*.22),370,(178,18,8), 0.58),
        glow_layer((PW,PH),int(PW*.66),int(PH*.22),188,(218,58,18),0.42),
    )
    d2 = ImageDraw.Draw(base)
    mcx,mcy = int(PW*.66), int(PH*.22)
    d2.ellipse([mcx-122,mcy-122,mcx+122,mcy+122], fill=(198,38,28))
    for crat in [(mcx-42,mcy-22,19),(mcx+32,mcy+36,13),(mcx-18,mcy+52,9)]:
        d2.ellipse([crat[0]-crat[2],crat[1]-crat[2],crat[0]+crat[2],crat[1]+crat[2]],
                   fill=(165,28,22))
    horizon = int(PH*.65)
    d2.rectangle([0,horizon,PW,PH], fill=(8,5,5))
    rng2 = random.Random(66)
    for _ in range(220):
        wx = rng2.randint(0,PW); wh = rng2.randint(28,68)
        d2.line([(wx,horizon),(wx+rng2.randint(-5,5),horizon-wh)],
                fill=(38,18,4,rng2.randint(55,130)), width=2)
    fx,fy = int(PW*.32), horizon
    d2.rectangle([fx-8,fy-82,fx+8,fy], fill=(3,2,2))
    d2.ellipse([fx-13,fy-114,fx+13,fy-84], fill=(3,2,2))
    base = comp(base, fade_bottom((PW,PH), 0.80))
    add_text(base, "CRIMSON HARVEST", "The fields remember.", tc=(198,58,58))
    return {"badge": badge_p, "preview": save_preview(base, slug),
            "title": "Crimson Harvest",
            "description": "A survival horror game set on a cursed rural farmstead, where each night the harvest moon rises and something walks the fields."}

# ── 10. Neon Cascade — cyberpunk platformer game ─────────────────────────────
def neon_cascade():
    slug = "neon-cascade"
    PINK = (255, 38, 158)
    CYAN = (0,  240, 230)

    # badge: black, cascading neon pixel blocks
    b = badge_bg((5, 5, 8))
    b = comp(b, glow_layer((BS,BS), BS//2,BS//2, 210, (255,18,148), 0.26))
    d = ImageDraw.Draw(b)
    BLOCK_COLS = [PINK, CYAN, (255,218,0), (118,58,255)]
    rng = random.Random(11)
    for col_i in range(6):
        bx = 78 + col_i * 60
        for row in range(12):
            by = 58 + row*38 + rng.randint(-9,9)
            bw2 = rng.randint(19,29); bh2 = rng.randint(13,21)
            bc = BLOCK_COLS[rng.randint(0,3)]
            d.rectangle([bx,by,bx+bw2,by+bh2], fill=(*bc, rng.randint(158,255)))
    badge_p = save_badge(b, slug)

    # preview: cyberpunk rooftops, neon-lit buildings, platformer character
    base = vgrad((PW,PH),(2,2,8),(8,3,18))
    base = comp(base,
        glow_layer((PW,PH),  200, int(PH*.30), 210, (255,18,98),  0.20),
        glow_layer((PW,PH),  500, int(PH*.28), 180, (0,195,255),  0.20),
        glow_layer((PW,PH),  820, int(PH*.32), 195, (195,0,255),  0.20),
        glow_layer((PW,PH), 1120, int(PH*.28), 165, (255,148,0),  0.20),
    )
    d2 = ImageDraw.Draw(base)
    rng1 = random.Random(88)
    x = 0
    while x < PW:
        bw = rng1.randint(58,138); bh = rng1.randint(198,458)
        d2.rectangle([x,PH-bh,x+bw,PH], fill=(9,7,16))
        nc = rng1.choice([PINK, CYAN, (255,198,0), (158,58,255)])
        for wy in range(PH-bh+14, PH-18, 24):
            if rng1.random() > 0.30:
                d2.rectangle([x+5,wy,x+bw-5,wy+5], fill=(*nc,rng1.randint(58,178)))
        x += bw + rng1.randint(4,24)
    # rooftop platforms
    rng2 = random.Random(99)
    platforms = [(52,int(PH*.75),198,18),(352,int(PH*.64),295,18),
                 (748,int(PH*.71),248,18),(1048,int(PH*.67),215,18)]
    for px,py,pw,ph2 in platforms:
        d2.rectangle([px,py,px+pw,py+ph2], fill=(19,14,28))
        edge_c = rng2.choice([PINK, CYAN])
        base = comp(base, glow_layer((PW,PH),px+pw//2,py,82,edge_c,0.36))
        d2 = ImageDraw.Draw(base)
    # player character silhouette on second platform
    pc_x,pc_y = 452, int(PH*.64)-4
    d2.rectangle([pc_x-8,pc_y-52,pc_x+8,pc_y], fill=(4,2,9))
    d2.ellipse([pc_x-13,pc_y-75,pc_x+13,pc_y-52], fill=(4,2,9))
    base = comp(base, fade_bottom((PW,PH), 0.70))
    add_text(base, "NEON CASCADE", "Jump. Dash. Survive.", tc=PINK, sc=CYAN)
    return {"badge": badge_p, "preview": save_preview(base, slug),
            "title": "Neon Cascade",
            "description": "A high-speed cyberpunk platformer where you vault across rain-soaked rooftops, dodging corporate enforcers and crumbling neon infrastructure."}

# ── main ──────────────────────────────────────────────────────────────────────
print("Generating content...")
content = [
    iron_meridian(),
    hollow_crown(),
    ember_falls(),
    skybound(),
    fracture_point(),
    last_cartographer(),
    void_protocol(),
    starfall_drift(),
    crimson_harvest(),
    neon_cascade(),
]

with open(f"{BASE}/content.json", "w") as f:
    json.dump(content, f, indent=2)

print(f"\nDone — {len(content)} items → {BASE}/content.json")
