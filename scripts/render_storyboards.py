import os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.ndimage import gaussian_filter

OUT = os.path.expanduser("~/dev/wh-camera/assets/presets")
W, H = 1280, 720

def add_grain_and_vignette(img, grain=10, vig=0.55):
    arr = np.array(img, dtype=np.float32)
    rng = np.random.default_rng(42)
    noise = rng.normal(0, grain, (H, W, 1))
    arr = np.clip(arr + noise, 0, 255)
    yy, xx = np.mgrid[0:H, 0:W]
    nx = (xx - W/2) / (W/2)
    ny = (yy - H/2) / (H/2)
    dist = np.sqrt(nx*nx + ny*ny)
    mask = np.clip(1.0 - vig * np.clip(dist - 0.55, 0, 1.5)**1.6, 0.15, 1.0)
    arr *= mask[..., None]
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))

def add_glow_layer(base_img, draw_fn, blur=35, alpha=1.0):
    layer = Image.new("RGB", (W, H), (0, 0, 0))
    d = ImageDraw.Draw(layer)
    draw_fn(d)
    if blur > 0:
        layer = layer.filter(ImageFilter.GaussianBlur(blur))
    a = np.array(base_img, dtype=np.float32)
    b = np.array(layer, dtype=np.float32) * alpha
    return Image.fromarray(np.clip(a + b, 0, 255).astype(np.uint8))

def draw_silhouette_figure(d, cx, by, h, color=(8, 8, 10), hood=True, cloak=True, lean=0, weapon=None):
    # Stylish grimdark hooded/cloaked silhouette
    w = h * 0.34
    head_r = h * 0.11
    head_y = by - h + head_r
    hx = cx + lean
    if cloak:
        pts = [
            (hx - w*0.55, head_y + head_r*0.7),
            (hx + w*0.55, head_y + head_r*0.7),
            (cx + w*0.85, by),
            (cx - w*0.85, by),
        ]
        d.polygon(pts, fill=color)
    else:
        d.rectangle([cx - w*0.42, head_y + head_r, cx + w*0.42, by], fill=color)
    if hood:
        d.polygon([
            (hx, head_y - head_r*1.25),
            (hx - head_r*1.15, head_y + head_r*0.9),
            (hx + head_r*1.15, head_y + head_r*0.9),
        ], fill=color)
    d.ellipse([hx - head_r, head_y - head_r, hx + head_r, head_y + head_r], fill=color)
    if weapon == "sword":
        d.line([(hx + w*0.4, by - h*0.45), (hx + w*1.5, by - h*0.15)], fill=color, width=max(2, int(h*0.03)))
    elif weapon == "lantern":
        lx, ly = int(hx + w*0.72), int(by - h*0.42)
        d.line([(hx + w*0.45, by - h*0.55), (lx, ly)], fill=color, width=max(2, int(h*0.025)))

def add_badge(img, code, subtitle):
    d = ImageDraw.Draw(img, "RGBA")
    # Subtle dark cinema letterbox tag in bottom-left
    d.rectangle([22, H - 68, 520, H - 20], fill=(8, 8, 10, 185), outline=(180, 140, 90, 120), width=1)
    try:
        f1 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
        f2 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
    except Exception:
        f1 = ImageFont.load_default()
        f2 = f1
    d.text((34, H - 62), f"wh-camera // {code}", fill=(235, 200, 140, 240), font=f1)
    d.text((34, H - 39), f"CINEMATOGRAPHY STORYBOARD - {subtitle}", fill=(175, 175, 185, 210), font=f2)
    return img

def grad_bg(top_rgb, bot_rgb):
    t = np.linspace(0, 1, H)[:, None, None]
    arr = (1 - t) * np.array(top_rgb, dtype=np.float32) + t * np.array(bot_rgb, dtype=np.float32)
    return Image.fromarray(np.broadcast_to(arr, (H, W, 3)).astype(np.uint8))

# 13: VERTIGO-FRACTURE
def make_13():
    img = grad_bg((12, 10, 14), (22, 12, 14))
    # Vertigo converging alley walls
    d = ImageDraw.Draw(img)
    vp = (460, 310)
    # Stretched canyon walls
    d.polygon([(0, 0), (420, 260), (420, 420), (0, H)], fill=(18, 18, 22))
    d.polygon([(W, 0), (540, 250), (540, 430), (W, H)], fill=(16, 14, 18))
    for i in range(1, 14):
        k = i / 14.0
        xL = int(vp[0] * (1 - k))
        xR = int(vp[0] + (W - vp[0]) * k)
        d.line([(vp[0], vp[1]), (xL, 0)], fill=(38, 32, 36), width=2)
        d.line([(vp[0], vp[1]), (xR, 0)], fill=(38, 32, 36), width=2)
        d.line([(vp[0], vp[1]), (xL, H)], fill=(45, 28, 28), width=2)
        d.line([(vp[0], vp[1]), (xR, H)], fill=(45, 28, 28), width=2)
    # Dual light sources: white-orange gunshot center-left + crimson Khorne glow lower-right
    img = add_glow_layer(img, lambda g: g.ellipse([480, 290, 740, 510], fill=(255, 145, 40)), blur=55, alpha=0.9)
    img = add_glow_layer(img, lambda g: g.ellipse([540, 340, 660, 440], fill=(255, 240, 190)), blur=18, alpha=0.95)
    img = add_glow_layer(img, lambda g: g.ellipse([780, 350, 1260, 720], fill=(220, 25, 25)), blur=65, alpha=0.9)
    d = ImageDraw.Draw(img)
    # Party staggered in background left
    draw_silhouette_figure(d, 250, 510, 190, (14, 16, 20))
    draw_silhouette_figure(d, 150, 470, 140, (20, 14, 24))
    # Unyielding shooter midground center-left
    draw_silhouette_figure(d, 430, 590, 300, (6, 6, 8))
    d.line([(455, 390), (600, 415)], fill=(10, 10, 12), width=14)
    # Crawling berserker huge in lower-right foreground
    d.polygon([(780, 560), (960, 390), (1180, 460), (1280, 720), (840, 720)], fill=(12, 5, 6))
    d.ellipse([865, 420, 965, 520], fill=(16, 6, 8))
    d.ellipse([892, 455, 912, 468], fill=(255, 50, 40))
    d.ellipse([922, 452, 942, 465], fill=(255, 50, 40))
    # Sparks line across breathing gap
    for i in range(18):
        sx = 600 + i * 16
        sy = 415 + i * 5 + (i % 3 - 1) * 14
        d.line([(sx, sy), (sx + 18, sy + 5)], fill=(255, 210, 120), width=2)
    img = img.rotate(6, resample=Image.BICUBIC, expand=False, fillcolor=(8, 6, 8))
    img = add_grain_and_vignette(img, 12, 0.5)
    return add_badge(img, "VERTIGO-FRACTURE", "16mm Dutch Tilt + Split-Diopter + Vertigo Stretch")

# 14: DE-PALMA-SPLIT-BETRAYAL
def make_14():
    img = grad_bg((14, 12, 16), (20, 16, 14))
    # Left half: warm candlelit banquet background in sharp focus
    img = add_glow_layer(img, lambda g: g.ellipse([120, 220, 480, 520], fill=(210, 120, 40)), blur=60, alpha=0.8)
    d = ImageDraw.Draw(img)
    # Left background archway + table + unwitting target raising goblet
    d.rectangle([0, 480, 620, H], fill=(18, 12, 10))
    draw_silhouette_figure(d, 300, 490, 210, (14, 10, 10), hood=False, cloak=False)
    d.line([(335, 370), (370, 330)], fill=(14, 10, 10), width=10)
    d.polygon([(362, 315), (382, 315), (374, 335), (370, 335)], fill=(220, 175, 90))
    # Hard vertical pitch-black pillar splitting the frame cleanly!
    d.rectangle([585, 0, 695, H], fill=(4, 4, 6))
    # Right half: extreme foreground close-up of gloved hand drawing gleaming curved dagger!
    img = add_glow_layer(img, lambda g: g.polygon([(830, 180), (1120, 420), (1080, 470), (800, 230)], fill=(160, 210, 235)), blur=25, alpha=0.55)
    d = ImageDraw.Draw(img)
    d.rectangle([585, 0, 695, H], fill=(4, 4, 6))
    # Huge foreground dark cloak + gloved hand + gleaming dagger inches from lens
    d.polygon([(700, H), (780, 240), (1280, 140), (1280, H)], fill=(12, 12, 16))
    # Curved blade razor sharp
    d.polygon([(770, 195), (975, 355), (945, 395), (755, 220)], fill=(205, 218, 230), outline=(10, 10, 12))
    d.line([(770, 200), (960, 365)], fill=(255, 255, 255), width=3)
    # Gloved grip
    d.ellipse([930, 345, 1085, 475], fill=(22, 18, 18), outline=(5, 5, 6), width=4)
    img = add_grain_and_vignette(img, 10, 0.45)
    return add_badge(img, "DE-PALMA-SPLIT-BETRAYAL", "Vertical Shadow Split-Diopter: Razor-Sharp Near + Far")

# 16: DIRTY-VOYEUR-OVS
def make_16():
    img = grad_bg((10, 12, 16), (14, 12, 12))
    # Illuminated covert deal inside narrow gap
    img = add_glow_layer(img, lambda g: g.ellipse([540, 240, 880, 560], fill=(220, 130, 45)), blur=65, alpha=0.95)
    img = add_glow_layer(img, lambda g: g.ellipse([680, 370, 740, 430], fill=(255, 235, 160)), blur=18, alpha=0.95)
    d = ImageDraw.Draw(img)
    # Two hooded figures over stone table in the revealed gap
    d.rectangle([550, 450, 890, 580], fill=(18, 14, 12))
    draw_silhouette_figure(d, 610, 470, 210, (12, 10, 12))
    draw_silhouette_figure(d, 820, 470, 215, (12, 10, 12))
    # Heavy 35%+ blurred/crushed dark foreground obstruction (door frame + slats + bars)
    obst = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(obst)
    od.rectangle([0, 0, 440, H], fill=(4, 4, 6, 255))
    od.rectangle([970, 0, W, H], fill=(4, 4, 6, 255))
    od.rectangle([0, 0, W, 110], fill=(4, 4, 6, 255))
    od.rectangle([0, 600, W, H], fill=(4, 4, 6, 255))
    # Vertical iron bars slicing the gap
    for bx in [485, 920]:
        od.rectangle([bx, 0, bx + 26, H], fill=(5, 5, 7, 255))
    # Blurred foreground shoulder jutting in from left
    od.ellipse([260, 260, 520, 780], fill=(3, 3, 5, 255))
    obst = obst.filter(ImageFilter.GaussianBlur(7))
    img = Image.alpha_composite(img.convert("RGBA"), obst).convert("RGB")
    img = add_grain_and_vignette(img, 11, 0.5)
    return add_badge(img, "DIRTY-VOYEUR-OVS", "35% Dark Foreground Obstruction Spy-Gap")

# 17: KON-SHATTERED-MIRROR
def make_17():
    img = grad_bg((10, 10, 14), (16, 12, 16))
    img = add_glow_layer(img, lambda g: g.ellipse([400, 130, 880, 590], fill=(150, 30, 35)), blur=75, alpha=0.85)
    d = ImageDraw.Draw(img)
    cx, cy = 640, 350
    # Draw angular mirror shards radiating from impact center
    shards = [
        [(cx, cy), (340, 110), (610, 60)],
        [(cx, cy), (620, 55), (930, 120)],
        [(cx, cy), (945, 135), (990, 420)],
        [(cx, cy), (975, 440), (740, 650)],
        [(cx, cy), (710, 655), (410, 610)],
        [(cx, cy), (390, 590), (290, 340)],
        [(cx, cy), (295, 320), (335, 125)],
    ]
    colors = [(55, 62, 72), (72, 42, 46), (48, 54, 65), (65, 34, 38), (45, 50, 58), (68, 36, 40), (58, 66, 76)]
    for poly, col in zip(shards, colors):
        d.polygon(poly, fill=col, outline=(220, 230, 240))
    # Inside shards: fractured horned demonic silhouette & two misaligned glowing crimson eyes
    d.polygon([(520, 440), (575, 220), (640, 270), (705, 215), (760, 440), (640, 520)], fill=(12, 8, 10))
    # Horns
    d.polygon([(565, 240), (460, 150), (540, 280)], fill=(14, 8, 10))
    d.polygon([(715, 240), (820, 140), (740, 280)], fill=(14, 8, 10))
    # Misaligned glowing eyes across crack
    img = add_glow_layer(img, lambda g: (g.ellipse([560, 305, 615, 335], fill=(255, 35, 30)), g.ellipse([670, 285, 725, 315], fill=(255, 35, 30))), blur=14, alpha=1.0)
    d = ImageDraw.Draw(img)
    d.ellipse([572, 312, 602, 327], fill=(255, 220, 190))
    d.ellipse([682, 292, 712, 307], fill=(255, 220, 190))
    # Razor crack lines over everything
    for poly in shards:
        d.line([poly[0], poly[1]], fill=(240, 245, 255), width=3)
        d.line([poly[0], poly[2]], fill=(10, 10, 12), width=2)
    img = add_grain_and_vignette(img, 11, 0.55)
    return add_badge(img, "KON-SHATTERED-MIRROR", "Satoshi Kon Fractured Glass Identity Reveal")

# 18: MIGNOLA-VOID
def make_18():
    # 70%+ pure flat solid pitch-black shapes + 1 tiny warm candle anchor!
    img = Image.new("RGB", (W, H), (5, 5, 7))
    # Tiny warm candle pocket
    img = add_glow_layer(img, lambda g: g.ellipse([710, 390, 910, 580], fill=(235, 145, 45)), blur=55, alpha=0.95)
    img = add_glow_layer(img, lambda g: g.ellipse([785, 445, 835, 505], fill=(255, 235, 165)), blur=14, alpha=1.0)
    d = ImageDraw.Draw(img)
    # Blocky Mignola stone crypt slabs carved out of flat black
    d.polygon([(640, 520), (960, 520), (980, 560), (620, 560)], fill=(45, 34, 26))
    d.polygon([(890, 280), (970, 280), (970, 520), (890, 520)], fill=(28, 22, 20))
    d.polygon([(650, 310), (710, 310), (710, 520), (650, 520)], fill=(22, 18, 18))
    # Tiny candle
    d.rectangle([804, 480, 816, 520], fill=(230, 210, 170))
    d.ellipse([805, 464, 815, 482], fill=(255, 245, 190))
    # Lone blocky hooded silhouette staring at candle, swallowed by huge flat black
    draw_silhouette_figure(d, 725, 535, 175, (6, 6, 8))
    # Autonomous Mignola flat black foreground shapes covering 70% of canvas
    d.polygon([(0, 0), (610, 0), (540, H), (0, H)], fill=(3, 3, 4))
    d.polygon([(1010, 0), (W, 0), (W, H), (1050, H)], fill=(3, 3, 4))
    d.rectangle([0, 0, W, 240], fill=(3, 3, 4))
    d.rectangle([0, 575, W, H], fill=(3, 3, 4))
    img = add_grain_and_vignette(img, 9, 0.3)
    return add_badge(img, "MIGNOLA-VOID", "70% Autonomous Flat Black + 1 Tiny Candle Anchor")

# 19: FAN-HO-GEOMETRIC-SLIT
def make_19():
    img = grad_bg((12, 14, 18), (18, 20, 24))
    # Huge diagonal razor-sharp Fan Ho light shaft slicing the entire alley!
    beam_poly = [(680, 0), (1120, 0), (560, H), (140, H)]
    img = add_glow_layer(img, lambda g: g.polygon(beam_poly, fill=(195, 205, 215)), blur=28, alpha=0.55)
    d = ImageDraw.Draw(img)
    d.polygon(beam_poly, fill=(155, 165, 175))
    # Hard architectural dark wall geometry slicing top-left and bottom-right into pure shadow
    d.polygon([(0, 0), (700, 0), (160, H), (0, H)], fill=(7, 8, 10))
    d.polygon([(1090, 0), (W, 0), (W, H), (530, H)], fill=(7, 8, 10))
    # Subtle stone stair/alley lines inside the beam
    for y in range(440, H, 26):
        d.line([(160, y), (920, y)], fill=(125, 132, 140), width=2)
    # Solitary crisp silhouette standing right on the threshold of light & shadow, casting long diagonal shadow!
    draw_silhouette_figure(d, 560, 560, 175, (6, 7, 9))
    d.polygon([(530, 560), (590, 560), (410, H), (290, H)], fill=(12, 13, 16))
    img = add_grain_and_vignette(img, 14, 0.45)
    return add_badge(img, "FAN-HO-GEOMETRIC-SLIT", "Razor-Sharp Diagonal Light Beam & Stark Silhouette")

# 20: CARAVAGGIO-TENEBRISM
def make_20():
    # 80% pure velvet darkness + 1 harsh high diagonal Renaissance beam
    img = Image.new("RGB", (W, H), (4, 3, 4))
    beam = [(140, 0), (420, 0), (960, H), (560, H)]
    img = add_glow_layer(img, lambda g: g.polygon(beam, fill=(215, 165, 95)), blur=42, alpha=0.52)
    img = add_glow_layer(img, lambda g: g.ellipse([480, 250, 760, 540], fill=(235, 175, 95)), blur=45, alpha=0.55)
    d = ImageDraw.Draw(img)
    # Sculptural dark figures emerging ONLY where the diagonal beam hits their brows/shoulders/hands
    draw_silhouette_figure(d, 540, 690, 390, (10, 8, 8))
    draw_silhouette_figure(d, 740, 700, 360, (8, 7, 7))
    # Lit highlights on brow/shoulder/clasped hands in beam
    d.pieslice([500, 310, 580, 390], 170, 290, fill=(225, 170, 110))
    d.pieslice([695, 345, 775, 425], 175, 285, fill=(215, 155, 95))
    d.ellipse([610, 470, 675, 515], fill=(210, 150, 95))
    # Crushed dark corners keeping 80% velvet blackness
    img = add_grain_and_vignette(img, 11, 0.72)
    return add_badge(img, "CARAVAGGIO-TENEBRISM", "80% Velvet Darkness + Single High Diagonal Beam")

# 21: FRIEDRICH-RUCKENFIGUR
def make_21():
    # Cold layered Romantic fog sea + lone rear silhouette on jagged rock precipice
    img = grad_bg((38, 48, 58), (155, 170, 180))
    # Distant misty mountain spires fading progressively lighter
    d = ImageDraw.Draw(img)
    d.polygon([(0, 420), (180, 260), (310, 340), (480, 210), (650, 350), (880, 190), (1080, 310), (W, 240), (W, H), (0, H)], fill=(85, 98, 110))
    img = add_glow_layer(img, lambda g: g.rectangle([0, 320, W, 620], fill=(165, 180, 190)), blur=55, alpha=0.55)
    d = ImageDraw.Draw(img)
    # Closer dark ridge
    d.polygon([(0, 500), (260, 410), (500, 490), (760, 420), (1040, 480), (W, 390), (W, H), (0, H)], fill=(38, 45, 52))
    img = add_glow_layer(img, lambda g: g.ellipse([180, 420, 1120, 640], fill=(155, 170, 180)), blur=45, alpha=0.4)
    d = ImageDraw.Draw(img)
    # Foreground jagged black precipice extending off bottom edge under viewer's feet
    d.polygon([(380, H), (530, 535), (690, 520), (790, 575), (920, H)], fill=(8, 10, 12))
    # Lone hooded rear silhouette contemplating the infinite abyss
    draw_silhouette_figure(d, 620, 530, 235, (6, 7, 9), weapon="sword")
    img = add_grain_and_vignette(img, 12, 0.5)
    return add_badge(img, "FRIEDRICH-RUCKENFIGUR", "Lone Rear Silhouette Facing Infinite Misty Abyss")

# 22: VAGABOND-SILENCE
def make_22():
    # 85% wind-swept empty pale ash/snow negative space + tiny lone swordsmen near bottom
    img = grad_bg((185, 188, 184), (132, 136, 132))
    d = ImageDraw.Draw(img)
    # Soft distant horizon
    d.rectangle([0, 595, W, H], fill=(82, 86, 84))
    # Wind-swept snow / falling ash streaks across the 85% vast emptiness
    rng = random.Random(7)
    for _ in range(140):
        x = rng.randint(0, W)
        y = rng.randint(0, H)
        l = rng.randint(14, 48)
        d.line([(x, y), (x + l, y + l // 4)], fill=(230, 234, 232), width=1)
    # Tiny off-center duelist silhouettes anchored near bottom edge
    draw_silhouette_figure(d, 260, 610, 78, (12, 12, 14), hood=False, weapon="sword")
    draw_silhouette_figure(d, 1010, 608, 72, (16, 16, 18), hood=True, weapon="sword")
    # Wind-bent blades of tall dead grass along bottom border
    for gx in range(0, W, 18):
        gh = rng.randint(25, 65)
        d.line([(gx, H), (gx + 22, H - gh)], fill=(18, 20, 20), width=2)
    img = add_grain_and_vignette(img, 10, 0.35)
    return add_badge(img, "VAGABOND-SILENCE", "85% Wind-Swept Negative Space Before the Slash")

# 23: WONG-KAR-WAI-RAIN-GLASS
def make_23():
    # Exterior cold blue rain peering through fogged glass into warm amber candlelit tavern
    img = grad_bg((10, 18, 30), (14, 24, 38))
    # Warm golden interior glow behind window panes
    img = add_glow_layer(img, lambda g: g.rectangle([160, 90, 1120, 620], fill=(195, 110, 35)), blur=55, alpha=0.85)
    img = add_glow_layer(img, lambda g: g.ellipse([540, 250, 740, 440], fill=(255, 205, 105)), blur=35, alpha=0.8)
    d = ImageDraw.Draw(img)
    # Soft weary silhouetted figures inside the warm tavern (slightly blurred)
    inner = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    idraw = ImageDraw.Draw(inner)
    draw_silhouette_figure(idraw, 430, 560, 240, (22, 14, 12, 235), hood=False)
    draw_silhouette_figure(idraw, 830, 570, 250, (20, 12, 12, 235), hood=True)
    idraw.rectangle([300, 510, 960, 630], fill=(18, 11, 9, 245))
    inner = inner.filter(ImageFilter.GaussianBlur(4))
    img = Image.alpha_composite(img.convert("RGBA"), inner).convert("RGB")
    d = ImageDraw.Draw(img)
    # Dark wooden window mullions framing the shot
    for vx in [0, 150, 632, 1120]:
        w_bar = 155 if vx in (0, 1120) else 20
        d.rectangle([vx, 0, vx + w_bar, H], fill=(6, 8, 12))
    for hy in [0, 355, 620]:
        h_bar = 95 if hy in (0, 620) else 18
        d.rectangle([0, hy, W, hy + h_bar], fill=(6, 8, 12))
    # Cold blue rain streaks & beaded droplets right on the foreground glass!
    rng = random.Random(23)
    for _ in range(180):
        rx = rng.randint(155, 1115)
        ry = rng.randint(95, 615)
        rl = rng.randint(18, 65)
        d.line([(rx, ry), (rx - 4, ry + rl)], fill=(140, 185, 225), width=1)
        d.ellipse([rx - 3, ry + rl - 3, rx + 3, ry + rl + 3], fill=(180, 215, 245))
    img = add_grain_and_vignette(img, 10, 0.45)
    return add_badge(img, "WONG-KAR-WAI-RAIN-GLASS", "Cold Rain-Streaked Window Into Warm Interior")

# 24: BEKSINSKI-BONE-MIST
def make_24():
    # Dusty ochre-ash surreal ossuary cathedral haze + minuscule lone pilgrim
    img = grad_bg((42, 36, 28), (118, 102, 80))
    d = ImageDraw.Draw(img)
    # Distant skeletal towering rib-arches dissolving in ochre mist
    for ax in [180, 440, 740, 1020]:
        d.polygon([(ax - 45, H), (ax - 20, 120), (ax + 20, 120), (ax + 45, H)], fill=(64, 54, 42))
        d.arc([ax - 170, 90, ax + 170, 430], 180, 360, fill=(62, 52, 40), width=18)
    img = add_glow_layer(img, lambda g: g.rectangle([0, 220, W, 620], fill=(135, 118, 92)), blur=65, alpha=0.55)
    d = ImageDraw.Draw(img)
    # Closer decayed jagged bone monoliths
    d.polygon([(0, H), (80, 180), (190, 240), (230, H)], fill=(28, 24, 20))
    d.polygon([(1040, H), (1090, 150), (1210, 210), (W, H)], fill=(28, 24, 20))
    # Cracked ash ground + minuscule lone wanderer
    d.rectangle([0, 570, W, H], fill=(24, 20, 16))
    draw_silhouette_figure(d, 635, 590, 56, (8, 7, 6))
    img = add_grain_and_vignette(img, 14, 0.52)
    return add_badge(img, "BEKSINSKI-BONE-MIST", "Surreal Ossuary Haze & Minuscule Lone Wanderer")

# 25: CREWDSON-TWILIGHT-TABLEAU
def make_25():
    # Wide blue-hour deserted village + 1 warm glowing open doorway on wet street
    img = grad_bg((14, 24, 46), (26, 42, 68))
    d = ImageDraw.Draw(img)
    # Deserted dark medieval village row houses across left & right
    houses = [(0, 250, 240, 520), (230, 210, 490, 520), (485, 270, 730, 520), (725, 220, 1020, 520), (1015, 260, W, 520)]
    for x0, y0, x1, y1 in houses:
        d.rectangle([x0, y0, x1, y1], fill=(12, 16, 26), outline=(22, 30, 44))
        d.polygon([(x0 - 10, y0), ((x0 + x1)//2, y0 - 85), (x1 + 10, y0)], fill=(10, 14, 22))
    # Wet cobblestone street
    d.rectangle([0, 520, W, H], fill=(12, 18, 30))
    # ONE single warm amber glowing open doorway off-center right spilling across wet street!
    img = add_glow_layer(img, lambda g: g.polygon([(830, 390), (895, 390), (960, H), (750, H)], fill=(245, 165, 55)), blur=42, alpha=0.85)
    d = ImageDraw.Draw(img)
    d.rectangle([838, 392, 888, 520], fill=(255, 215, 125))
    # Low ground fog curling across cold blue street
    img = add_glow_layer(img, lambda g: g.ellipse([-100, 490, 780, 660], fill=(70, 95, 130)), blur=55, alpha=0.45)
    d = ImageDraw.Draw(img)
    # Single eerie motionless figure standing in the amber light pool
    draw_silhouette_figure(d, 862, 570, 118, (8, 10, 16))
    img = add_grain_and_vignette(img, 10, 0.5)
    return add_badge(img, "CREWDSON-TWILIGHT-TABLEAU", "Blue-Hour Deserted Street + 1 Warm Glowing Doorway")

# 26: SHADOW-ONLY-TELL
def make_26():
    # Nosferatu / German Expressionism: giant distorted monster shadow looming up wall over tiny terrified character!
    img = grad_bg((26, 22, 18), (16, 14, 12))
    # Single low candle glow on stone wall
    img = add_glow_layer(img, lambda g: g.ellipse([80, 120, 920, 680], fill=(185, 125, 55)), blur=85, alpha=0.75)
    d = ImageDraw.Draw(img)
    # Stone stair/wall lines
    for y in range(80, H, 52):
        d.line([(0, y), (W, y)], fill=(42, 34, 26), width=2)
    # MASSIVE distorted pitch-black Nosferatu/monster shadow stretching up the wall from off-screen left!
    d.polygon([
        (0, H), (0, 260), (260, 140), (390, 60), (460, 150),
        (560, 190), (760, 120), (830, 155), (710, 240), (850, 215),
        (720, 310), (620, 390), (540, H)
    ], fill=(6, 5, 6))
    # Long jagged shadow claws reaching toward small terrified figure on right!
    for cy in [150, 185, 225, 265]:
        d.polygon([(700, cy + 20), (935, cy - 20), (710, cy + 40)], fill=(6, 5, 6))
    # Small terrified figure backed against right wall holding tiny sputtering candle
    img = add_glow_layer(img, lambda g: g.ellipse([930, 440, 1060, 560], fill=(255, 195, 85)), blur=25, alpha=0.85)
    d = ImageDraw.Draw(img)
    draw_silhouette_figure(d, 1040, 650, 210, (12, 10, 10), hood=False)
    d.ellipse([986, 488, 998, 506], fill=(255, 245, 195))
    img = add_grain_and_vignette(img, 12, 0.52)
    return add_badge(img, "SHADOW-ONLY-TELL", "Off-Screen Threat Told Purely Through Giant Cast Shadow")

jobs = [
    ("13-vertigo-fracture.jpg", make_13),
    ("14-de-palma-split-betrayal.jpg", make_14),
    ("16-dirty-voyeur-ovs.jpg", make_16),
    ("17-kon-shattered-mirror.jpg", make_17),
    ("18-mignola-void.jpg", make_18),
    ("19-fan-ho-geometric-slit.jpg", make_19),
    ("20-caravaggio-tenebrism.jpg", make_20),
    ("21-friedrich-ruckenfigur.jpg", make_21),
    ("22-vagabond-silence.jpg", make_22),
    ("23-wong-kar-wai-rain-glass.jpg", make_23),
    ("24-beksinski-bone-mist.jpg", make_24),
    ("25-crewdson-twilight-tableau.jpg", make_25),
    ("26-shadow-only-tell.jpg", make_26),
]

for fname, fn in jobs:
    out_path = os.path.join(OUT, fname)
    im = fn()
    im.save(out_path, "JPEG", quality=92)
    print("Rendered", fname)
print("ALL 13 STORYBOARDS DONE!")
