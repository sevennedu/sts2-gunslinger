import os, math, random
from PIL import Image, ImageDraw, ImageFilter

ROOT = r"C:\Users\Eduardo\.gemini\antigravity\scratch\Gunslinger\Gunslinger"

def ensure_dir(p):
    os.makedirs(p, exist_ok=True)
    return p

def radial_bg(w, h, inner_rgb, outer_rgb, cx=0.5, cy=0.45):
    img = Image.new("RGBA", (w, h), (*outer_rgb, 255))
    px = img.load()
    max_d = math.hypot(max(cx, 1 - cx) * w, max(cy, 1 - cy) * h)
    for y in range(h):
        dy = (y - cy * h)
        for x in range(w):
            dx = (x - cx * w)
            t = min(1.0, math.hypot(dx, dy) / max_d)
            t = t ** 1.15
            r = int(inner_rgb[0] * (1 - t) + outer_rgb[0] * t)
            g = int(inner_rgb[1] * (1 - t) + outer_rgb[1] * t)
            b = int(inner_rgb[2] * (1 - t) + outer_rgb[2] * t)
            px[x, y] = (r, g, b, 255)
    return img

def make_outline_from_alpha(img, color=(255, 240, 200, 235), radius=4):
    alpha = img.split()[3]
    dilated = alpha.filter(ImageFilter.MaxFilter(radius * 2 + 1))
    out = Image.new("RGBA", img.size, (0, 0, 0, 0))
    solid = Image.new("RGBA", img.size, color)
    out.paste(solid, (0, 0), dilated)
    return out

def draw_cylinder(draw, cx, cy, r, loaded=6, total=6, angle_deg=0, brass=(226, 155, 56), dark=(38, 26, 20), highlight_last=False):
    draw.ellipse([cx - r - 3, cy - r - 3, cx + r + 3, cy + r + 3], fill=(20, 14, 12, 255))
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(*brass, 255), outline=(255, 220, 140, 255), width=max(2, r // 14))
    inner = int(r * 0.84)
    draw.ellipse([cx - inner, cy - inner, cx + inner, cy + inner], fill=(95, 65, 34, 255))
    hub = max(3, int(r * 0.19))
    draw.ellipse([cx - hub, cy - hub, cx + hub, cy + hub], fill=(*dark, 255), outline=(220, 175, 95, 255), width=max(1, r // 22))
    ring_r = r * 0.54
    hole_r = r * 0.21
    for i in range(total):
        a = math.radians(angle_deg - 90 + i * (360.0 / total))
        hx = cx + math.cos(a) * ring_r
        hy = cy + math.sin(a) * ring_r
        draw.ellipse([hx - hole_r, hy - hole_r, hx + hole_r, hy + hole_r], fill=(*dark, 255), outline=(55, 38, 25, 255), width=max(1, r // 25))
        if i < loaded:
            b_col = (255, 95, 40, 255) if (highlight_last and i == loaded - 1) else (235, 190, 95, 255)
            pr = hole_r * 0.76
            draw.ellipse([hx - pr, hy - pr, hx + pr, hy + pr], fill=b_col, outline=(255, 240, 185, 255), width=max(1, r // 30))
            cr = hole_r * 0.34
            draw.ellipse([hx - cr, hy - cr, hx + cr, hy + cr], fill=(205, 120, 55, 255))

def draw_revolver(draw, x, y, scale=1.0, angle=0.0, silver=False, muzzle_flash=False):
    # Draws a stylized side-profile Peacemaker revolver onto a temp layer and rotates
    w, h = int(340 * scale), int(220 * scale)
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    metal_hi = (225, 235, 248, 255) if silver else (228, 172, 82, 255)
    metal_mid = (155, 170, 190, 255) if silver else (138, 98, 52, 255)
    metal_lo = (70, 80, 96, 255) if silver else (64, 44, 28, 255)
    grip_col = (88, 36, 22, 255) if not silver else (42, 32, 52, 255)

    # Grip
    grip = [
        (int(78 * scale), int(98 * scale)),
        (int(114 * scale), int(98 * scale)),
        (int(96 * scale), int(176 * scale)),
        (int(52 * scale), int(168 * scale)),
    ]
    d.polygon(grip, fill=grip_col, outline=(25, 15, 12, 255))
    d.ellipse([int(56 * scale), int(154 * scale), int(94 * scale), int(182 * scale)], fill=grip_col, outline=metal_hi, width=max(1, int(2 * scale)))

    # Trigger guard
    d.arc([int(104 * scale), int(102 * scale), int(152 * scale), int(144 * scale)], 0, 190, fill=metal_mid, width=max(2, int(5 * scale)))
    # Trigger
    d.line([int(126 * scale), int(104 * scale), int(120 * scale), int(126 * scale)], fill=metal_hi, width=max(2, int(4 * scale)))

    # Frame & cylinder
    d.rounded_rectangle([int(92 * scale), int(66 * scale), int(188 * scale), int(112 * scale)], radius=max(2, int(6 * scale)), fill=metal_lo, outline=metal_hi, width=max(1, int(2 * scale)))
    d.rounded_rectangle([int(122 * scale), int(68 * scale), int(178 * scale), int(108 * scale)], radius=max(2, int(5 * scale)), fill=metal_mid, outline=metal_hi, width=max(1, int(2 * scale)))
    # Flutes on cylinder
    for fy in (78, 92):
        d.rounded_rectangle([int(130 * scale), int(fy * scale), int(170 * scale), int((fy + 7) * scale)], radius=max(1, int(3 * scale)), fill=metal_lo)

    # Hammer
    d.polygon([
        (int(88 * scale), int(72 * scale)),
        (int(72 * scale), int(52 * scale)),
        (int(84 * scale), int(48 * scale)),
        (int(102 * scale), int(68 * scale)),
    ], fill=metal_hi, outline=metal_lo)

    # Barrel + ejector rod
    d.rectangle([int(178 * scale), int(66 * scale), int(286 * scale), int(84 * scale)], fill=metal_mid, outline=metal_hi, width=max(1, int(2 * scale)))
    d.rectangle([int(178 * scale), int(84 * scale), int(262 * scale), int(94 * scale)], fill=metal_lo, outline=metal_mid, width=max(1, int(1 * scale)))
    # Front sight
    d.polygon([(int(272 * scale), int(66 * scale)), (int(283 * scale), int(54 * scale)), (int(286 * scale), int(66 * scale))], fill=metal_hi)

    if muzzle_flash:
        fx, fy = int(290 * scale), int(75 * scale)
        pts = []
        for i in range(12):
            ang = i * math.pi / 6
            rad = (46 if i % 2 == 0 else 18) * scale
            pts.append((fx + math.cos(ang) * rad, fy + math.sin(ang) * rad))
        d.polygon(pts, fill=(255, 165, 35, 235))
        pts2 = [(fx + math.cos(i * math.pi / 4) * (26 if i % 2 == 0 else 10) * scale,
                 fy + math.sin(i * math.pi / 4) * (26 if i % 2 == 0 else 10) * scale) for i in range(8)]
        d.polygon(pts2, fill=(255, 245, 180, 255))

    if angle != 0:
        layer = layer.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True)
    return layer, (int(x), int(y))

def draw_bullet(d, cx, cy, w, h, body=(218, 162, 62), tip=(195, 115, 58), glow=None):
    if glow:
        d.ellipse([cx - w, cy - h * 0.7, cx + w, cy + h * 0.7], fill=(*glow, 70))
    # Casing
    d.rounded_rectangle([cx - w // 2, cy - int(h * 0.15), cx + w // 2, cy + h // 2], radius=max(2, w // 6), fill=(*body, 255), outline=(255, 235, 170, 255), width=max(1, w // 12))
    # Rim
    d.rectangle([cx - int(w * 0.56), cy + int(h * 0.40), cx + int(w * 0.56), cy + h // 2], fill=(245, 198, 98, 255))
    # Nose cone
    d.polygon([
        (cx - w // 2, cy - int(h * 0.12)),
        (cx, cy - h // 2),
        (cx + w // 2, cy - int(h * 0.12)),
    ], fill=(*tip, 255), outline=(255, 230, 190, 255))

# ==============================================================================
# 1. ANIMATED CHARACTER FRAMES (Supersampled 640x720 -> 320x360 RGBA)
# ==============================================================================
def render_gunslinger_frame(
    bob_y=0,
    lean_x=0,
    coat_flare=0,
    arm_angle=-8,
    muzzle_flash=False,
    cylinder_spin=False,
    power_aura=False,
    hurt_flash=False,
    kneel_t=0.0,
    ember_bright=1.0,
    shell_eject=0.0,
    resting=False,
):
    SS = 2
    W, H = 320 * SS, 360 * SS
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    cx = W // 2 + int(lean_x * SS)
    ground_y = int(336 * SS)
    kneel_drop = int(kneel_t * 58 * SS)
    by = int(bob_y * SS) + kneel_drop

    # Ground shadow
    sh_w = int((92 + coat_flare * 0.5) * SS)
    d.ellipse([cx - sh_w, ground_y - 16 * SS, cx + sh_w, ground_y + 14 * SS], fill=(8, 6, 10, 155))

    # Optional High-Noon Power Aura behind character
    if power_aura:
        for rad, alpha in [(145 * SS, 45), (112 * SS, 85), (82 * SS, 130)]:
            d.ellipse([cx - rad, ground_y - 180 * SS - rad + by, cx + rad, ground_y - 180 * SS + rad + by], fill=(255, 175, 45, alpha))
        # Sunburst rays
        acx, acy = cx, ground_y - 185 * SS + by
        for i in range(12):
            a = i * (math.pi / 6)
            x2 = acx + math.cos(a) * 150 * SS
            y2 = acy + math.sin(a) * 150 * SS
            d.line([acx, acy, x2, y2], fill=(255, 220, 120, 150), width=4 * SS)

    # Campfire if resting
    if resting:
        fx, fy = cx + 82 * SS, ground_y - 10 * SS
        d.ellipse([fx - 46 * SS, fy - 52 * SS, fx + 46 * SS, fy + 16 * SS], fill=(255, 135, 35, 85))
        for lx in (-22, 0, 22):
            d.rounded_rectangle([fx + (lx - 14) * SS, fy - 8 * SS, fx + (lx + 14) * SS, fy + 6 * SS], radius=4 * SS, fill=(72, 42, 24, 255))
        d.polygon([(fx - 26 * SS, fy - 4 * SS), (fx, fy - 62 * SS), (fx + 26 * SS, fy - 4 * SS)], fill=(255, 125, 28, 235))
        d.polygon([(fx - 14 * SS, fy - 4 * SS), (fx, fy - 42 * SS), (fx + 14 * SS, fy - 4 * SS)], fill=(255, 225, 110, 255))

    # Boots & Legs
    leg_top = ground_y - 115 * SS + by
    left_boot_x = cx - 32 * SS
    right_boot_x = cx + 26 * SS
    # Left leg
    d.polygon([
        (cx - 34 * SS, leg_top),
        (cx - 10 * SS, leg_top),
        (left_boot_x + 12 * SS, ground_y - 8 * SS),
        (left_boot_x - 16 * SS, ground_y - 8 * SS),
    ], fill=(34, 28, 36, 255), outline=(16, 12, 18, 255))
    # Right leg
    r_foot_y = ground_y - int((8 - kneel_t * 6) * SS)
    d.polygon([
        (cx + 8 * SS, leg_top),
        (cx + 34 * SS, leg_top),
        (right_boot_x + 18 * SS + int(kneel_t * 18 * SS), r_foot_y),
        (right_boot_x - 10 * SS, r_foot_y),
    ], fill=(30, 24, 32, 255), outline=(16, 12, 18, 255))
    # Leather boots + brass spurs
    for bx in (left_boot_x, right_boot_x + int(kneel_t * 10 * SS)):
        d.rounded_rectangle([bx - 18 * SS, ground_y - 26 * SS, bx + 20 * SS, ground_y - 2 * SS], radius=6 * SS, fill=(58, 32, 20, 255), outline=(22, 12, 10, 255), width=2 * SS)
        d.ellipse([bx - 24 * SS, ground_y - 16 * SS, bx - 14 * SS, ground_y - 6 * SS], fill=(230, 175, 72, 255))

    # Long Western Duster Trenchcoat (back tails)
    torso_top = ground_y - 225 * SS + by
    flare = int(coat_flare * SS)
    d.polygon([
        (cx - 52 * SS, torso_top + 10 * SS),
        (cx + 48 * SS, torso_top + 10 * SS),
        (cx + 72 * SS + flare, ground_y - 24 * SS),
        (cx - 84 * SS - flare, ground_y - 20 * SS),
    ], fill=(56, 34, 26, 255), outline=(22, 13, 12, 255))

    # Inner waistcoat / dark vest
    d.polygon([
        (cx - 38 * SS, torso_top + 6 * SS),
        (cx + 38 * SS, torso_top + 6 * SS),
        (cx + 34 * SS, leg_top + 12 * SS),
        (cx - 34 * SS, leg_top + 12 * SS),
    ], fill=(36, 28, 34, 255), outline=(18, 14, 18, 255))

    # Gun belt + Brass buckle
    belt_y = leg_top + 2 * SS
    d.rounded_rectangle([cx - 42 * SS, belt_y - 8 * SS, cx + 42 * SS, belt_y + 10 * SS], radius=4 * SS, fill=(72, 40, 22, 255), outline=(24, 14, 10, 255), width=2 * SS)
    d.rounded_rectangle([cx - 12 * SS, belt_y - 10 * SS, cx + 14 * SS, belt_y + 12 * SS], radius=3 * SS, fill=(232, 175, 68, 255), outline=(90, 56, 18, 255), width=2 * SS)

    # Diagonal Bullet Bandolier across chest
    d.line([cx - 38 * SS, torso_top + 14 * SS, cx + 34 * SS, belt_y - 8 * SS], fill=(82, 46, 24, 255), width=14 * SS)
    for bi in range(6):
        t = (bi + 0.5) / 6.0
        bx = int((cx - 34 * SS) * (1 - t) + (cx + 30 * SS) * t)
        bby = int((torso_top + 18 * SS) * (1 - t) + (belt_y - 10 * SS) * t)
        d.rounded_rectangle([bx - 4 * SS, bby - 8 * SS, bx + 4 * SS, bby + 8 * SS], radius=2 * SS, fill=(238, 186, 78, 255), outline=(60, 36, 14, 255), width=1 * SS)

    # Duster Shoulder Mantle / Capelet
    d.polygon([
        (cx - 64 * SS, torso_top + 16 * SS),
        (cx + 60 * SS, torso_top + 16 * SS),
        (cx + 72 * SS + flare // 2, torso_top + 68 * SS),
        (cx - 76 * SS - flare // 2, torso_top + 72 * SS),
    ], fill=(76, 46, 34, 255), outline=(24, 14, 12, 255))

    # Crimson Bandana Scarf with flowing tail
    d.polygon([
        (cx - 42 * SS, torso_top + 2 * SS),
        (cx + 42 * SS, torso_top + 2 * SS),
        (cx + 22 * SS, torso_top + 42 * SS),
        (cx - 32 * SS, torso_top + 34 * SS),
    ], fill=(168, 34, 38, 255), outline=(42, 10, 14, 255))
    d.polygon([
        (cx - 34 * SS, torso_top + 12 * SS),
        (cx - 78 * SS - flare, torso_top + 34 * SS),
        (cx - 62 * SS - flare, torso_top + 54 * SS),
        (cx - 26 * SS, torso_top + 28 * SS),
    ], fill=(142, 26, 32, 255), outline=(38, 10, 14, 255))

    # Head (shadowed under hat) + Glowing Amber Eyes + Cigar Ember
    head_cy = torso_top - 22 * SS
    hat_tilt = int(kneel_t * 22 * SS)
    d.ellipse([cx - 28 * SS, head_cy - 28 * SS + hat_tilt // 2, cx + 28 * SS, head_cy + 26 * SS + hat_tilt // 2], fill=(24, 18, 22, 255), outline=(12, 8, 12, 255), width=2 * SS)

    if kneel_t < 0.85:
        eye_y = head_cy - 2 * SS + hat_tilt // 2
        eb = min(255, int(235 * ember_bright))
        # Glowing piercing eyes facing right (toward enemies)
        d.polygon([(cx + 2 * SS, eye_y), (cx + 13 * SS, eye_y - 3 * SS), (cx + 15 * SS, eye_y + 3 * SS)], fill=(255, eb, 75, 255))
        d.polygon([(cx + 18 * SS, eye_y - 1 * SS), (cx + 25 * SS, eye_y - 3 * SS), (cx + 26 * SS, eye_y + 2 * SS)], fill=(255, eb, 75, 255))
        # Cigar + glowing ember tip
        d.line([cx + 16 * SS, head_cy + 14 * SS, cx + 36 * SS, head_cy + 11 * SS], fill=(92, 58, 36, 255), width=4 * SS)
        d.ellipse([cx + 33 * SS, head_cy + 8 * SS, cx + 40 * SS, head_cy + 15 * SS], fill=(255, 110, 25, 255))

    # Wide-Brim Gunslinger Hat
    hat_y = head_cy - 18 * SS + hat_tilt
    # Crown
    d.polygon([
        (cx - 34 * SS, hat_y + 4 * SS),
        (cx - 24 * SS, hat_y - 38 * SS),
        (cx + 2 * SS, hat_y - 32 * SS),
        (cx + 26 * SS, hat_y - 38 * SS),
        (cx + 36 * SS, hat_y + 4 * SS),
    ], fill=(46, 30, 24, 255), outline=(16, 10, 10, 255))
    # Brass studded hatband
    d.rectangle([cx - 34 * SS, hat_y - 6 * SS, cx + 36 * SS, hat_y + 3 * SS], fill=(128, 36, 28, 255))
    for hx in range(-24, 30, 12):
        d.ellipse([cx + (hx - 2) * SS, hat_y - 4 * SS, cx + (hx + 2) * SS, hat_y], fill=(235, 182, 74, 255))
    # Sweeping Brim
    d.pieslice([cx - 72 * SS, hat_y - 8 * SS, cx + 76 * SS, hat_y + 20 * SS], 175, 365, fill=(36, 22, 18, 255), outline=(14, 8, 8, 255), width=2 * SS)
    d.arc([cx - 72 * SS, hat_y - 6 * SS, cx + 76 * SS, hat_y + 16 * SS], 185, 355, fill=(180, 125, 68, 180), width=2 * SS)

    # Front Arm + Brass Peacemaker Revolver
    sh_x, sh_y = cx + 18 * SS, torso_top + 28 * SS
    rad = math.radians(arm_angle)
    hand_dist = 56 * SS
    hx = sh_x + int(math.cos(rad) * hand_dist)
    hy = sh_y + int(math.sin(rad) * hand_dist)
    d.line([sh_x, sh_y, hx, hy], fill=(66, 38, 28, 255), width=18 * SS)
    d.ellipse([hx - 10 * SS, hy - 10 * SS, hx + 10 * SS, hy + 10 * SS], fill=(42, 26, 22, 255))

    rev_img, _ = draw_revolver(d, 0, 0, scale=0.46 * SS, angle=-arm_angle, silver=False, muzzle_flash=muzzle_flash)
    rx = hx - rev_img.width // 4
    ry = hy - rev_img.height // 2
    img.alpha_composite(rev_img, (max(0, rx), max(0, ry)))

    # Reload spinning cylinder hologram VFX
    if cylinder_spin:
        c_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        cd = ImageDraw.Draw(c_layer)
        draw_cylinder(cd, hx + 46 * SS, hy - 34 * SS, 32 * SS, loaded=6, total=6, angle_deg=int(shell_eject * 360), highlight_last=True)
        img.alpha_composite(c_layer)

    # Ejected brass shell casing arc
    if shell_eject > 0:
        sx = hx + int((10 - shell_eject * 55) * SS)
        sy = hy - int((45 * math.sin(shell_eject * math.pi)) * SS)
        d.rounded_rectangle([sx - 5 * SS, sy - 3 * SS, sx + 5 * SS, sy + 3 * SS], radius=2 * SS, fill=(245, 195, 80, 240))

    # Hurt flash tint
    if hurt_flash:
        r, g, b, a = img.split()
        r = r.point(lambda v: min(255, int(v * 1.35 + 65)))
        img = Image.merge("RGBA", (r, g, b, a))

    return img.resize((320, 360), Image.Resampling.LANCZOS)

def generate_character_animations():
    char_dir = ensure_dir(os.path.join(ROOT, "images", "character"))
    frames_meta = {}

    # 1. Idle (6 frames)
    idle_files = []
    for i in range(6):
        phase = (i / 6.0) * 2 * math.pi
        im = render_gunslinger_frame(
            bob_y=math.sin(phase) * 3.0,
            coat_flare=4 + math.sin(phase - 0.6) * 5.0,
            arm_angle=16 + math.sin(phase) * 3.0,
            ember_bright=0.82 + 0.18 * math.sin(phase * 2),
        )
        fn = f"idle_{i}.png"
        im.save(os.path.join(char_dir, fn))
        idle_files.append(fn)
    frames_meta["Idle"] = (idle_files, 7.0, True)

    # 2. Attack (5 frames: snap aim -> muzzle flash -> heavy recoil -> settle)
    atk_specs = [
        dict(lean_x=6, arm_angle=-2, muzzle_flash=False, coat_flare=8, shell_eject=0.0),
        dict(lean_x=10, arm_angle=-4, muzzle_flash=True, coat_flare=14, shell_eject=0.25),
        dict(lean_x=-6, arm_angle=-24, muzzle_flash=False, coat_flare=18, shell_eject=0.55),
        dict(lean_x=-3, arm_angle=-12, muzzle_flash=False, coat_flare=10, shell_eject=0.85),
        dict(lean_x=0, arm_angle=8, muzzle_flash=False, coat_flare=5, shell_eject=0.0),
    ]
    atk_files = []
    for i, sp in enumerate(atk_specs):
        fn = f"attack_{i}.png"
        render_gunslinger_frame(**sp).save(os.path.join(char_dir, fn))
        atk_files.append(fn)
    frames_meta["Attack"] = (atk_files, 14.0, False)

    # 3. Cast / Reload (5 frames: cylinder flip + spin + lock)
    cast_files = []
    for i in range(5):
        t = (i + 1) / 5.0
        fn = f"cast_{i}.png"
        render_gunslinger_frame(
            bob_y=-2 * math.sin(t * math.pi),
            arm_angle=-14 + 6 * math.sin(t * math.pi),
            cylinder_spin=(i in (1, 2, 3)),
            shell_eject=t,
            coat_flare=7,
        ).save(os.path.join(char_dir, fn))
        cast_files.append(fn)
    frames_meta["Cast"] = (cast_files, 12.0, False)

    # 4. PowerUp (5 frames: High Noon golden aura)
    pwr_files = []
    for i in range(5):
        fn = f"power_{i}.png"
        render_gunslinger_frame(
            bob_y=-4 if i in (1, 2, 3) else 0,
            arm_angle=-48 if i in (1, 2, 3) else -15,
            power_aura=(i in (1, 2, 3)),
            coat_flare=16 if i in (1, 2, 3) else 8,
            ember_bright=1.25,
        ).save(os.path.join(char_dir, fn))
        pwr_files.append(fn)
    frames_meta["PowerUp"] = (pwr_files, 11.0, False)

    # 5. Hurt (3 frames)
    hurt_files = []
    for i, lx in enumerate([-14, -18, -7]):
        fn = f"hurt_{i}.png"
        render_gunslinger_frame(
            lean_x=lx,
            bob_y=4,
            arm_angle=28,
            coat_flare=14,
            hurt_flash=(i == 0),
        ).save(os.path.join(char_dir, fn))
        hurt_files.append(fn)
    frames_meta["Hurt"] = (hurt_files, 10.0, False)

    # 6. Dead / Die (4 frames, holds last frame)
    dead_files = []
    for i, kt in enumerate([0.25, 0.55, 0.85, 1.0]):
        fn = f"dead_{i}.png"
        render_gunslinger_frame(
            lean_x=-10 * kt,
            arm_angle=35 + 30 * kt,
            kneel_t=kt,
            coat_flare=12 * (1 - kt * 0.5),
            ember_bright=max(0.1, 1.0 - kt),
        ).save(os.path.join(char_dir, fn))
        dead_files.append(fn)
    frames_meta["Dead"] = (dead_files, 7.0, False)

    # Rest site & Merchant textures
    render_gunslinger_frame(bob_y=12, arm_angle=24, resting=True, coat_flare=8).save(os.path.join(char_dir, "gunslinger_rest.png"))
    render_gunslinger_frame(bob_y=0, arm_angle=20, coat_flare=5).save(os.path.join(char_dir, "gunslinger_merchant.png"))

    # Write Godot 4 .tscn scenes
    scenes_dir = ensure_dir(os.path.join(ROOT, "scenes"))

    # Build gunslinger_visuals.tscn with SpriteFrames covering both PascalCase and lowercase triggers
    all_unique_pngs = []
    for files, _, _ in frames_meta.values():
        for fn in files:
            if fn not in all_unique_pngs:
                all_unique_pngs.append(fn)

    ext_lines = []
    id_map = {}
    for idx, fn in enumerate(all_unique_pngs, start=1):
        eid = f"{idx}_tex"
        id_map[fn] = eid
        ext_lines.append(f'[ext_resource type="Texture2D" path="res://Gunslinger/images/character/{fn}" id="{eid}"]')

    # Map aliases so every possible game/BaseLib trigger resolves!
    anim_defs = [
        ("Idle", frames_meta["Idle"]),
        ("idle", frames_meta["Idle"]),
        ("idle_loop", frames_meta["Idle"]),
        ("Attack", frames_meta["Attack"]),
        ("attack", frames_meta["Attack"]),
        ("Cast", frames_meta["Cast"]),
        ("cast", frames_meta["Cast"]),
        ("PowerUp", frames_meta["PowerUp"]),
        ("powerup", frames_meta["PowerUp"]),
        ("Hit", frames_meta["Hurt"]),
        ("hit", frames_meta["Hurt"]),
        ("Hurt", frames_meta["Hurt"]),
        ("hurt", frames_meta["Hurt"]),
        ("Dead", frames_meta["Dead"]),
        ("dead", frames_meta["Dead"]),
        ("Die", frames_meta["Dead"]),
        ("die", frames_meta["Dead"]),
    ]

    anim_blocks = []
    for aname, (flist, fps, loop) in anim_defs:
        fr_entries = ", ".join(
            f'{{\n"duration": 1.0,\n"texture": ExtResource("{id_map[fn]}")\n}}' for fn in flist
        )
        loop_str = "true" if loop else "false"
        anim_blocks.append(
            f'{{\n"frames": [{fr_entries}],\n"loop": {loop_str},\n"name": &"{aname}",\n"speed": {fps:.1f}\n}}'
        )

    tscn_visuals = f"""[gd_scene load_steps={len(all_unique_pngs) + 2} format=3]

{chr(10).join(ext_lines)}

[sub_resource type="SpriteFrames" id="SpriteFrames_gunslinger"]
animations = [{", ".join(anim_blocks)}]

[node name="GunslingerVisuals" type="Node2D"]

[node name="Bounds" type="Control" parent="."]
unique_name_in_owner = true
offset_left = -120.0
offset_top = -315.0
offset_right = 120.0
offset_bottom = 0.0

[node name="Visuals" type="Node2D" parent="."]
unique_name_in_owner = true

[node name="AnimatedSprite2D" type="AnimatedSprite2D" parent="Visuals"]
position = Vector2(0, -168)
sprite_frames = SubResource("SpriteFrames_gunslinger")
animation = &"Idle"
autoplay = "Idle"
"""
    with open(os.path.join(scenes_dir, "gunslinger_visuals.tscn"), "w", encoding="utf-8") as f:
        f.write(tscn_visuals)

    # Rest site scene (root Sprite2D auto-converted by NRestSiteCharacterFactory)
    tscn_rest = """[gd_scene load_steps=2 format=3]

[ext_resource type="Texture2D" path="res://Gunslinger/images/character/gunslinger_rest.png" id="1_rest"]

[node name="GunslingerRest" type="Sprite2D"]
position = Vector2(0, -160)
texture = ExtResource("1_rest")
"""
    with open(os.path.join(scenes_dir, "gunslinger_rest.tscn"), "w", encoding="utf-8") as f:
        f.write(tscn_rest)

    # Merchant scene (Node2D with %Visuals Sprite2D auto-converted by NMerchantCharacterFactory)
    tscn_merchant = """[gd_scene load_steps=2 format=3]

[ext_resource type="Texture2D" path="res://Gunslinger/images/character/gunslinger_merchant.png" id="1_merch"]

[node name="GunslingerMerchant" type="Node2D"]

[node name="Visuals" type="Sprite2D" parent="."]
unique_name_in_owner = true
position = Vector2(0, -155)
texture = ExtResource("1_merch")
"""
    with open(os.path.join(scenes_dir, "gunslinger_merchant.tscn"), "w", encoding="utf-8") as f:
        f.write(tscn_merchant)

# ==============================================================================
# 2. CHARACTER UI, MOD ICON, RELICS, POTION, POWERS
# ==============================================================================
def generate_ui_and_items():
    charui = ensure_dir(os.path.join(ROOT, "images", "charui"))

    # Ammo HUD icon (74x74) & text_ammo (24x24)
    ammo_big = Image.new("RGBA", (148, 148), (0, 0, 0, 0))
    draw_cylinder(ImageDraw.Draw(ammo_big), 74, 74, 62, loaded=6, total=6, highlight_last=True)
    ammo_big.resize((74, 74), Image.Resampling.LANCZOS).save(os.path.join(charui, "ammo_icon.png"))

    ammo_txt = Image.new("RGBA", (96, 96), (0, 0, 0, 0))
    draw_bullet(ImageDraw.Draw(ammo_txt), 48, 50, 44, 74, glow=(255, 195, 70))
    ammo_txt.resize((24, 24), Image.Resampling.LANCZOS).save(os.path.join(charui, "text_ammo.png"))

    # Energy Orb (74x74) & text_energy (24x24) - Sheriff Brass Sunburst Star
    e_big = Image.new("RGBA", (148, 148), (0, 0, 0, 0))
    ed = ImageDraw.Draw(e_big)
    ed.ellipse([10, 10, 138, 138], fill=(58, 30, 16, 255), outline=(245, 188, 72, 255), width=7)
    ed.ellipse([22, 22, 126, 126], fill=(168, 82, 24, 255))
    pts = []
    for i in range(12):
        a = -math.pi / 2 + i * math.pi / 6
        rad = 48 if i % 2 == 0 else 23
        pts.append((74 + math.cos(a) * rad, 74 + math.sin(a) * rad))
    ed.polygon(pts, fill=(255, 215, 95, 255), outline=(255, 248, 200, 255))
    ed.ellipse([58, 58, 90, 90], fill=(255, 245, 185, 255))
    e_big.resize((74, 74), Image.Resampling.LANCZOS).save(os.path.join(charui, "big_energy.png"))
    e_big.resize((24, 24), Image.Resampling.LANCZOS).save(os.path.join(charui, "text_energy.png"))

    # Character Icon (128x128) & Outline & Map Marker
    c_icon = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    cd = ImageDraw.Draw(c_icon)
    cd.ellipse([24, 24, 232, 232], fill=(42, 24, 20, 255), outline=(232, 172, 68, 255), width=10)
    # Hat + glowing eyes + bandana inside badge
    cd.polygon([(56, 122), (82, 58), (128, 72), (174, 58), (200, 122)], fill=(58, 36, 26, 255), outline=(20, 12, 10, 255))
    cd.rectangle([58, 108, 198, 120], fill=(158, 34, 34, 255))
    cd.pieslice([26, 108, 230, 146], 175, 365, fill=(38, 22, 16, 255), outline=(228, 170, 72, 255), width=4)
    cd.polygon([(70, 162), (186, 162), (128, 220)], fill=(168, 32, 36, 255), outline=(45, 10, 14, 255))
    cd.polygon([(92, 144), (116, 138), (118, 150)], fill=(255, 200, 65, 255))
    cd.polygon([(164, 144), (140, 138), (138, 150)], fill=(255, 200, 65, 255))
    icon_128 = c_icon.resize((128, 128), Image.Resampling.LANCZOS)
    icon_128.save(os.path.join(charui, "character_icon_gunslinger.png"))
    make_outline_from_alpha(icon_128, (255, 235, 180, 255), radius=3).save(os.path.join(charui, "character_icon_gunslinger_outline.png"))
    icon_128.save(os.path.join(charui, "map_marker_gunslinger.png"))

    # Character Select Portrait (132x195) & Locked
    cs = radial_bg(264, 390, (175, 78, 32), (22, 14, 20), 0.5, 0.38)
    csd = ImageDraw.Draw(cs)
    csd.ellipse([150, 34, 236, 120], fill=(255, 195, 85, 165))
    hero = render_gunslinger_frame(bob_y=0, arm_angle=-10, muzzle_flash=False, coat_flare=10)
    cs.alpha_composite(hero.resize((264, 298), Image.Resampling.LANCZOS), (0, 86))
    csd.rectangle([0, 0, 263, 389], outline=(230, 168, 65, 255), width=6)
    cs_small = cs.resize((132, 195), Image.Resampling.LANCZOS)
    cs_small.save(os.path.join(charui, "char_select_gunslinger.png"))
    locked = cs_small.convert("L").point(lambda v: int(v * 0.38)).convert("RGBA")
    locked.save(os.path.join(charui, "char_select_gunslinger_locked.png"))

    # Mod Image (420x420)
    mod_im = radial_bg(420, 420, (152, 64, 26), (18, 12, 18), 0.5, 0.45)
    md = ImageDraw.Draw(mod_im)
    draw_cylinder(md, 210, 210, 155, loaded=6, total=6, highlight_last=True)
    hero_m = render_gunslinger_frame(arm_angle=-6, muzzle_flash=True, coat_flare=12)
    mod_im.alpha_composite(hero_m, (50, 52))
    md.rounded_rectangle([6, 6, 413, 413], radius=22, outline=(236, 178, 72, 255), width=8)
    mod_im.save(os.path.join(ROOT, "mod_image.png"))

    # Relics (94x94, outline 94x94, big 256x256)
    rel_dir = ensure_dir(os.path.join(ROOT, "images", "relics"))
    rel_big_dir = ensure_dir(os.path.join(rel_dir, "big"))

    def save_relic(name, img256):
        img256.save(os.path.join(rel_big_dir, f"{name}.png"))
        r94 = img256.resize((94, 94), Image.Resampling.LANCZOS)
        r94.save(os.path.join(rel_dir, f"{name}.png"))
        make_outline_from_alpha(r94, (255, 240, 190, 240), radius=3).save(os.path.join(rel_dir, f"{name}_outline.png"))

    # 1. Brass Peacemaker
    r1 = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    r1d = ImageDraw.Draw(r1)
    r1d.ellipse([36, 36, 220, 220], fill=(255, 185, 65, 55))
    rev, _ = draw_revolver(r1d, 0, 0, scale=0.82, angle=24, silver=False, muzzle_flash=False)
    r1.alpha_composite(rev, ((256 - rev.width) // 2, (256 - rev.height) // 2))
    save_relic("brass_peacemaker", r1)

    # 2. Lucky Spur
    r2 = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    r2d = ImageDraw.Draw(r2)
    # Golden star wheel + U-yoke
    cx, cy = 148, 128
    pts = []
    for i in range(16):
        a = i * math.pi / 8
        rad = 68 if i % 2 == 0 else 28
        pts.append((cx + math.cos(a) * rad, cy + math.sin(a) * rad))
    r2d.polygon(pts, fill=(242, 186, 68, 255), outline=(255, 242, 175, 255))
    r2d.arc([28, 72, 148, 184], 90, 270, fill=(195, 138, 52, 255), width=18)
    r2d.line([88, 76, 142, 118], fill=(228, 172, 68, 255), width=14)
    r2d.line([88, 180, 142, 138], fill=(228, 172, 68, 255), width=14)
    r2d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=(92, 54, 22, 255), outline=(255, 232, 150, 255), width=4)
    save_relic("lucky_spur", r2)

    # 3. Obsidian Cylinder
    r3 = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    r3d = ImageDraw.Draw(r3)
    draw_cylinder(r3d, 128, 128, 92, loaded=8, total=8, brass=(68, 48, 98), dark=(18, 12, 28), highlight_last=True)
    save_relic("obsidian_cylinder", r3)

    # Potion: Gunpowder Tonic (256x256 + outline)
    pot_dir = ensure_dir(os.path.join(ROOT, "images", "potions"))
    pot_out_dir = ensure_dir(os.path.join(pot_dir, "outline"))
    pot = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pot)
    # Whiskey/gunpowder flask with glowing ember liquid
    pd.rounded_rectangle([68, 78, 188, 222], radius=28, fill=(52, 34, 28, 245), outline=(215, 165, 85, 255), width=6)
    pd.rounded_rectangle([78, 118, 178, 212], radius=20, fill=(238, 108, 28, 245))
    pd.ellipse([96, 136, 132, 172], fill=(255, 215, 95, 190))
    pd.rectangle([106, 44, 150, 82], fill=(160, 125, 78, 255), outline=(235, 195, 120, 255), width=4)
    pd.rounded_rectangle([102, 26, 154, 50], radius=6, fill=(118, 68, 34, 255), outline=(58, 32, 16, 255), width=3)
    pot.save(os.path.join(pot_dir, "gunpowder_tonic.png"))
    make_outline_from_alpha(pot, (255, 235, 185, 245), radius=5).save(os.path.join(pot_out_dir, "gunpowder_tonic.png"))

    # Powers (64x64 + big 256x256)
    pwr_dir = ensure_dir(os.path.join(ROOT, "images", "powers"))
    pwr_big_dir = ensure_dir(os.path.join(pwr_dir, "big"))

    def save_power(name, img256):
        img256.save(os.path.join(pwr_big_dir, f"{name}.png"))
        img256.resize((64, 64), Image.Resampling.LANCZOS).save(os.path.join(pwr_dir, f"{name}.png"))

    # 1. piercing_ammo_power
    p1 = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    p1d = ImageDraw.Draw(p1)
    draw_bullet(p1d, 128, 132, 86, 176, body=(185, 212, 242), tip=(235, 248, 255), glow=(110, 195, 255))
    save_power("piercing_ammo_power", p1)

    # 2. incendiary_ammo_power
    p2 = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    p2d = ImageDraw.Draw(p2)
    p2d.polygon([(128, 18), (196, 120), (172, 218), (84, 218), (60, 120)], fill=(255, 105, 24, 210))
    draw_bullet(p2d, 128, 140, 82, 162, body=(215, 125, 38), tip=(255, 72, 22), glow=(255, 120, 20))
    save_power("incendiary_ammo_power", p2)

    # 3. powder_burn_power
    p3 = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    p3d = ImageDraw.Draw(p3)
    for rad, col in [(98, (185, 38, 18, 220)), (72, (248, 118, 24, 245)), (44, (255, 226, 98, 255))]:
        pts = [(128 + math.cos(i * math.pi / 5) * (rad if i % 2 == 0 else rad * 0.52),
                136 + math.sin(i * math.pi / 5) * (rad if i % 2 == 0 else rad * 0.52)) for i in range(10)]
        p3d.polygon(pts, fill=col)
    save_power("powder_burn_power", p3)

    # 4. bounty_mark_power (Crimson Crosshair)
    p4 = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    p4d = ImageDraw.Draw(p4)
    p4d.ellipse([36, 36, 220, 220], outline=(235, 48, 48, 255), width=16)
    p4d.ellipse([78, 78, 178, 178], outline=(255, 165, 65, 255), width=10)
    p4d.line([128, 14, 128, 242], fill=(245, 58, 58, 255), width=12)
    p4d.line([14, 128, 242, 128], fill=(245, 58, 58, 255), width=12)
    p4d.ellipse([112, 112, 144, 144], fill=(255, 220, 95, 255))
    save_power("bounty_mark_power", p4)

    # 5. bandolier_power
    p5 = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    p5d = ImageDraw.Draw(p5)
    p5d.line([34, 42, 222, 214], fill=(108, 58, 28, 255), width=36)
    p5d.line([222, 42, 34, 214], fill=(92, 48, 22, 255), width=36)
    for i in range(4):
        t = 0.2 + i * 0.2
        draw_bullet(p5d, int(256 * t), int(256 * t), 28, 58)
        draw_bullet(p5d, int(256 * (1 - t)), int(256 * t), 28, 58)
    save_power("bandolier_power", p5)

    # 6. iron_grit_power (Shield + Sheriff Star)
    p6 = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    p6d = ImageDraw.Draw(p6)
    p6d.polygon([(46, 40), (210, 40), (202, 150), (128, 232), (54, 150)], fill=(72, 92, 118, 255), outline=(228, 178, 78, 255))
    pts = [(128 + math.cos(-math.pi / 2 + i * math.pi / 5) * (58 if i % 2 == 0 else 25),
            126 + math.sin(-math.pi / 2 + i * math.pi / 5) * (58 if i % 2 == 0 else 25)) for i in range(10)]
    p6d.polygon(pts, fill=(242, 188, 72, 255))
    save_power("iron_grit_power", p6)

    # 7. gunslinger_form_power (Blazing Golden Cylinder Halo)
    p7 = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    p7d = ImageDraw.Draw(p7)
    p7d.ellipse([16, 16, 240, 240], fill=(255, 165, 32, 95))
    draw_cylinder(p7d, 128, 128, 88, loaded=6, total=6, brass=(250, 192, 68), highlight_last=True)
    save_power("gunslinger_form_power", p7)

# ==============================================================================
# 3. ALL 26 CUSTOM CARD PORTRAITS (1000x760 HD + 250x190 standard)
# ==============================================================================
CARD_THEMES = {
    "gun_strike":       ((175, 82, 32),  (22, 14, 20), "revolver_shot"),
    "take_cover":       ((68, 96, 128),  (18, 22, 32), "cover_shield"),
    "fan_shot":         ((215, 108, 28), (28, 14, 18), "last_shot"),
    "quick_reload":     ((185, 132, 42), (24, 18, 16), "reload_cylinder"),
    "hair_trigger":     ((235, 175, 48), (28, 18, 14), "lightning_gun"),
    "double_tap":       ((190, 72, 36),  (24, 12, 18), "double_shot"),
    "warning_shot":     ((148, 112, 58), (22, 18, 26), "warning_ricochet"),
    "spin_cylinder":    ((165, 128, 52), (20, 18, 24), "spin_cyl"),
    "combat_roll":      ((76, 112, 136), (18, 20, 28), "roll_dodge"),
    "ricochet_shot":    ((212, 156, 44), (24, 16, 28), "ricochet_lines"),
    "deadeye_mark":     ((198, 36, 42),  (22, 10, 16), "crosshair"),
    "buckshot":         ((208, 92, 28),  (26, 14, 16), "buckshot_blast"),
    "speedloader":      ((218, 164, 56), (24, 18, 22), "speedloader"),
    "pistol_whip":      ((142, 86, 54),  (20, 14, 18), "pistol_whip"),
    "silver_bullets":   ((120, 178, 232),(16, 22, 38), "silver_bullets"),
    "dragons_breath":   ((238, 86, 22),  (32, 10, 12), "fire_bullets"),
    "showdown":         ((215, 118, 36), (28, 12, 18), "showdown_duel"),
    "smoke_bomb":       ((92, 104, 116), (18, 20, 24), "smoke_cloud"),
    "quick_draw":       ((232, 182, 58), (24, 18, 28), "quick_draw"),
    "bandolier_card":   ((168, 108, 46), (22, 16, 18), "bandolier"),
    "iron_grit_card":   ((86, 124, 162), (16, 22, 34), "iron_star"),
    "trick_shot":       ((192, 138, 225),(22, 14, 34), "trick_coin"),
    "fan_the_hammer":   ((242, 112, 26), (34, 12, 16), "fan_hammer"),
    "high_noon":        ((252, 168, 42), (38, 14, 18), "high_noon"),
    "russian_roulette": ((188, 32, 42),  (16, 10, 16), "roulette"),
    "gunslinger_form":  ((248, 188, 56), (32, 16, 24), "legend_west"),
}

def generate_card_art():
    c_dir = ensure_dir(os.path.join(ROOT, "images", "card_portraits"))
    c_big = ensure_dir(os.path.join(c_dir, "big"))
    rng = random.Random(1885)

    for name, (inner, outer, motif) in CARD_THEMES.items():
        W, H = 1000, 760
        im = radial_bg(W, H, inner, outer, 0.52, 0.46)
        d = ImageDraw.Draw(im)

        # Atmospheric dust/ember particles
        for _ in range(38):
            px, py = rng.randint(40, W - 40), rng.randint(40, H - 40)
            pr = rng.randint(2, 7)
            d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=(255, 215, 130, rng.randint(45, 145)))

        if motif in ("revolver_shot", "last_shot", "lightning_gun", "pistol_whip"):
            rev, _ = draw_revolver(d, 0, 0, scale=2.2, angle=8 if motif != "pistol_whip" else -32,
                                   silver=(motif == "lightning_gun"), muzzle_flash=(motif != "pistol_whip"))
            im.alpha_composite(rev, ((W - rev.width) // 2 - 30, (H - rev.height) // 2))
            if motif == "last_shot":
                draw_cylinder(d, 220, 210, 120, loaded=1, total=6, highlight_last=True)
            elif motif == "lightning_gun":
                d.line([180, 160, 440, 340, 390, 430, 860, 290], fill=(255, 245, 150, 230), width=12)

        elif motif in ("double_shot", "fan_hammer"):
            count = 2 if motif == "double_shot" else 3
            for i in range(count):
                rev, _ = draw_revolver(d, 0, 0, scale=1.55, angle=-12 + i * 14, muzzle_flash=True)
                im.alpha_composite(rev, (140 + i * 110, 110 + i * 115))

        elif motif in ("reload_cylinder", "spin_cyl", "speedloader", "roulette"):
            loaded = 1 if motif == "roulette" else (6 if motif == "speedloader" else 4)
            brass = (210, 58, 58) if motif == "roulette" else (232, 168, 62)
            if motif == "spin_cyl":
                for a in (15, 35):
                    draw_cylinder(d, W // 2, H // 2, 225, loaded=4, total=6, angle_deg=a, brass=(140, 105, 48))
            draw_cylinder(d, W // 2, H // 2, 230, loaded=loaded, total=6, angle_deg=0, brass=brass, highlight_last=True)
            if motif in ("reload_cylinder", "speedloader"):
                for bi in range(3):
                    draw_bullet(d, 175 + bi * 75, 560 - bi * 35, 54, 120, glow=(255, 200, 80))

        elif motif in ("cover_shield", "roll_dodge", "iron_star"):
            d.polygon([(310, 120), (690, 120), (660, 460), (500, 660), (340, 460)],
                      fill=(58, 78, 104, 235), outline=(235, 182, 74, 255))
            pts = [(500 + math.cos(-math.pi / 2 + i * math.pi / 5) * (155 if i % 2 == 0 else 65),
                    375 + math.sin(-math.pi / 2 + i * math.pi / 5) * (155 if i % 2 == 0 else 65)) for i in range(10)]
            d.polygon(pts, fill=(242, 186, 68, 255))
            if motif == "roll_dodge":
                for arc_i in range(3):
                    d.arc([150 + arc_i * 45, 160, 850 - arc_i * 45, 620], 195, 345, fill=(180, 225, 255, 180), width=10)

        elif motif in ("ricochet_lines", "trick_coin", "warning_ricochet"):
            pts = [(120, 580), (390, 170), (680, 540), (890, 190)]
            d.line(pts, fill=(255, 225, 95, 245), width=14)
            for px, py in pts[1:]:
                d.ellipse([px - 42, py - 42, px + 42, py + 42], fill=(255, 190, 55, 165))
                if motif == "trick_coin":
                    d.ellipse([px - 34, py - 34, px + 34, py + 34], fill=(245, 195, 68, 255), outline=(255, 245, 185, 255), width=5)

        elif motif == "crosshair":
            cx, cy = W // 2, H // 2
            for r, w in [(250, 18), (165, 12), (80, 8)]:
                d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(245, 56, 56, 245), width=w)
            d.line([cx - 320, cy, cx + 320, cy], fill=(255, 75, 75, 255), width=14)
            d.line([cx, cy - 300, cx, cy + 300], fill=(255, 75, 75, 255), width=14)
            d.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], fill=(255, 220, 95, 255))

        elif motif == "buckshot_blast":
            for i in range(9):
                ang = math.radians(-32 + i * 8)
                x2 = 160 + math.cos(ang) * 760
                y2 = 420 + math.sin(ang) * 760
                d.line([160, 420, x2, y2], fill=(255, 195, 78, 220), width=12)
                d.ellipse([x2 - 22, y2 - 22, x2 + 22, y2 + 22], fill=(255, 235, 150, 245))

        elif motif in ("silver_bullets", "fire_bullets"):
            is_silver = motif == "silver_bullets"
            for i in range(4):
                bx = 260 + i * 160
                by = 410 - (i % 2) * 45
                draw_bullet(
                    d, bx, by, 102, 250,
                    body=(188, 218, 248) if is_silver else (225, 120, 34),
                    tip=(240, 250, 255) if is_silver else (255, 62, 18),
                    glow=(115, 195, 255) if is_silver else (255, 115, 22),
                )

        elif motif == "smoke_cloud":
            for sx, sy, sr in [(320, 420, 170), (500, 350, 210), (680, 420, 175), (430, 480, 155), (585, 485, 155)]:
                d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(138, 148, 162, 165))
            draw_cylinder(d, 500, 390, 115, loaded=3, total=6)

        elif motif == "bandolier":
            d.line([120, 120, 880, 640], fill=(104, 56, 26, 255), width=88)
            d.line([880, 120, 120, 640], fill=(88, 46, 22, 255), width=88)
            for i in range(6):
                t = 0.16 + i * 0.135
                draw_bullet(d, int(W * t), int(H * t), 58, 132, glow=(255, 195, 70))
                draw_bullet(d, int(W * (1 - t)), int(H * t), 58, 132, glow=(255, 195, 70))

        elif motif in ("showdown_duel", "quick_draw", "high_noon", "legend_west"):
            # Blazing Western Sun + Hero Silhouette
            sun_r = 250 if motif in ("high_noon", "legend_west") else 185
            d.ellipse([W // 2 - sun_r, H // 2 - sun_r - 30, W // 2 + sun_r, H // 2 + sun_r - 30], fill=(255, 208, 88, 215))
            hero = render_gunslinger_frame(
                arm_angle=-6 if motif != "legend_west" else -38,
                muzzle_flash=(motif in ("showdown_duel", "high_noon")),
                power_aura=(motif == "legend_west"),
                coat_flare=14,
            )
            hero_big = hero.resize((540, 608), Image.Resampling.LANCZOS)
            im.alpha_composite(hero_big, ((W - hero_big.width) // 2, H - hero_big.height + 18))

        # Subtle dark vignette frame for StS2 card integration
        d.rectangle([0, 0, W - 1, H - 1], outline=(16, 10, 12, 220), width=14)

        im.save(os.path.join(c_big, f"{name}.png"))
        im.resize((250, 190), Image.Resampling.LANCZOS).save(os.path.join(c_dir, f"{name}.png"))

    # Fallback default card.png also updated to Gunslinger theme
    im_def = Image.open(os.path.join(c_big, "gun_strike.png"))
    im_def.save(os.path.join(c_big, "card.png"))
    im_def.resize((250, 190), Image.Resampling.LANCZOS).save(os.path.join(c_dir, "card.png"))

if __name__ == "__main__":
    generate_character_animations()
    generate_ui_and_items()
    generate_card_art()
    print("All custom animations, Godot scenes, UI icons, relics, powers, potions, and 26 HD card portraits generated!")
