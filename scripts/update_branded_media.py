import os
import shutil
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import arabic_reshaper
from bidi.algorithm import get_display

BASE_DIR = r"D:\winch-hegazy"
IMG_DIR = os.path.join(BASE_DIR, "assets", "images")
BACKUP_DIR = r"C:\Users\Mustafa\.gemini\antigravity\brain\0c2fa87d-4361-4a93-afa4-170a8a089f74\scratch\orig_media"
os.makedirs(BACKUP_DIR, exist_ok=True)

FONT_BOLD = r"C:\Windows\Fonts\tahomabd.ttf"
FONT_REG = r"C:\Windows\Fonts\tahoma.ttf"
FONT_ARIAL_B = r"C:\Windows\Fonts\arialbd.ttf"


def ar(text: str) -> str:
    return get_display(arabic_reshaper.reshape(text))


def get_src(filename: str) -> Image.Image:
    src = os.path.join(IMG_DIR, filename)
    bak = os.path.join(BACKUP_DIR, filename)
    if not os.path.exists(bak) and os.path.exists(src):
        shutil.copy2(src, bak)
    return Image.open(bak if os.path.exists(bak) else src)


def save_dual(img: Image.Image, base_name: str, quality_webp: int = 84, quality_jpg: int = 86):
    rgb = img.convert("RGB")
    webp_path = os.path.join(IMG_DIR, f"{base_name}.webp")
    jpg_path = os.path.join(IMG_DIR, f"{base_name}.jpg")
    rgb.save(webp_path, "WEBP", quality=quality_webp, method=6)
    rgb.save(jpg_path, "JPEG", quality=quality_jpg, optimize=True)
    return os.path.getsize(webp_path) / 1024.0


def find_perspective_coeffs(src_pts, dst_pts):
    """Return 8-tuple for PIL Image.transform(..., Image.Transform.PERSPECTIVE)."""
    matrix = []
    for p1, p2 in zip(dst_pts, src_pts):
        matrix.append([p1[0], p1[1], 1, 0, 0, 0, -p2[0] * p1[0], -p2[0] * p1[1]])
        matrix.append([0, 0, 0, p1[0], p1[1], 1, -p2[1] * p1[0], -p2[1] * p1[1]])
    A = np.matrix(matrix, dtype=float)
    B = np.array(src_pts).reshape(8)
    res = np.dot(np.linalg.inv(A.T * A) * A.T, B)
    return np.array(res).reshape(8)


def warp_strip_onto_quad(base_img: Image.Image, strip_rgba: Image.Image, dst_quad):
    """Warp rectangular strip_rgba into dst_quad [(tl),(tr),(br),(bl)] onto base_img."""
    sw, sh = strip_rgba.size
    src_quad = [(0, 0), (sw, 0), (sw, sh), (0, sh)]
    coeffs = find_perspective_coeffs(src_quad, dst_quad)
    warped = strip_rgba.transform(
        base_img.size,
        Image.Transform.PERSPECTIVE,
        coeffs,
        resample=Image.Resampling.BICUBIC,
    )
    out = base_img.convert("RGBA")
    out.alpha_composite(warped)
    return out.convert("RGB")


def make_rail_plate(width: int, height: int, bg_left=(185, 22, 34), bg_right=(145, 18, 28),
                    text="01032194206   •   01283038303", text_color=(255, 255, 255),
                    top_rim=(245, 130, 135), bot_rim=(95, 10, 18), shadow=True, font_ratio=0.54) -> Image.Image:
    plate = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    px = plate.load()
    for x in range(width):
        t = x / max(1, width - 1)
        r = int(bg_left[0] * (1 - t) + bg_right[0] * t)
        g = int(bg_left[1] * (1 - t) + bg_right[1] * t)
        b = int(bg_left[2] * (1 - t) + bg_right[2] * t)
        for y in range(height):
            if y < 2:
                px[x, y] = (*top_rim, 235)
            elif y >= height - 2:
                px[x, y] = (*bot_rim, 235)
            else:
                px[x, y] = (r, g, b, 250)

    if text:
        draw = ImageDraw.Draw(plate)
        font_size = int(height * font_ratio)
        font = ImageFont.truetype(FONT_ARIAL_B, font_size)
        bbox = draw.textbbox((0, 0), text, font=font)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        tx = (width - tw) // 2
        ty = (height - th) // 2 - bbox[1]
        if shadow:
            draw.text((tx + 2, ty + 2), text, font=font, fill=(40, 5, 10, 190))
        draw.text((tx, ty), text, font=font, fill=(*text_color, 245))
    return plate


def update_red_truck_branding():
    img = get_src("hegazy_red_truck_branding.webp").convert("RGB")
    plate = make_rail_plate(
        960,
        74,
        bg_left=(194, 22, 36),
        bg_right=(162, 24, 34),
        text="01032194206   •   01283038303",
        top_rim=(225, 100, 108),
        bot_rim=(110, 14, 24),
    )
    dst_quad = [(268, 624), (622, 505), (622, 537), (268, 672)]
    img = warp_strip_onto_quad(img, plate, dst_quad)

    rgba = img.convert("RGBA")
    ribbon = Image.new("RGBA", img.size, (0, 0, 0, 0))
    rdraw = ImageDraw.Draw(ribbon)
    rdraw.rounded_rectangle([(20, 934), (748, 1004)], radius=18, fill=(11, 15, 23, 236), outline=(245, 158, 11, 230), width=3)
    logo = Image.open(os.path.join(IMG_DIR, "logo_sm.png")).convert("RGBA").resize((52, 52), Image.Resampling.LANCZOS)
    ribbon.paste(logo, (682, 943), logo)

    f_title = ImageFont.truetype(FONT_BOLD, 22)
    f_num = ImageFont.truetype(FONT_ARIAL_B, 25)
    t_ar = ar("أوناش إنقاذ أولاد حجازي")
    ba = rdraw.textbbox((0, 0), t_ar, font=f_title)
    aw = ba[2] - ba[0]
    rdraw.text((666 - aw, 955), t_ar, font=f_title, fill=(255, 255, 255, 255))
    rdraw.rounded_rectangle([(34, 944), (394, 994)], radius=12, fill=(220, 38, 38, 255))
    num_txt = "01032194206 • 01283038303"
    bn = rdraw.textbbox((0, 0), num_txt, font=f_num)
    nx = 34 + (360 - (bn[2] - bn[0])) // 2
    rdraw.text((nx, 954 - bn[1]), num_txt, font=f_num, fill=(254, 240, 138, 255))
    rgba.alpha_composite(ribbon)

    kb = save_dual(rgba, "hegazy_red_truck_branding")
    print(f"hegazy_red_truck_branding updated: {kb:.1f} KB")


def update_red_truck_heavy():
    img = get_src("hegazy_red_truck_heavy.webp").convert("RGB")
    # Size: 1200x1600 -> cover from behind cab box x=480 to rear x=806
    plate = make_rail_plate(
        960,
        74,
        bg_left=(186, 24, 34),
        bg_right=(148, 22, 32),
        text="01032194206  •  01283038303",
        top_rim=(215, 95, 102),
        bot_rim=(102, 14, 24),
    )
    dst_quad = [(480, 1002), (806, 764), (806, 799), (480, 1054)]
    img = warp_strip_onto_quad(img, plate, dst_quad)
    # Resize smoothly to 900x1200 (still crisp vertical 3:4 portrait, under 125 KB WebP)
    img_opt = img.resize((900, 1200), Image.Resampling.LANCZOS)
    kb = save_dual(img_opt, "hegazy_red_truck_heavy", quality_webp=80)
    print(f"hegazy_red_truck_heavy updated: {kb:.1f} KB")


def update_scania_truck_head():
    img = get_src("hegazy_scania_truck_head.webp").convert("RGB")
    # Match dusk warm-grey metal flatbed trim so patches don't glow bright white
    plate_left = make_rail_plate(
        340,
        28,
        bg_left=(148, 142, 144),
        bg_right=(162, 155, 156),
        text="",
        top_rim=(128, 122, 124),
        bot_rim=(108, 102, 104),
        shadow=False,
    )
    img = warp_strip_onto_quad(img, plate_left, [(30, 412), (314, 411), (314, 434), (30, 435)])

    plate_right = make_rail_plate(
        520,
        36,
        bg_left=(172, 165, 166),
        bg_right=(188, 180, 180),
        text="01032194206  •  01283038303",
        text_color=(165, 24, 34),
        top_rim=(150, 144, 146),
        bot_rim=(125, 120, 122),
        shadow=False,
        font_ratio=0.52,
    )
    img = warp_strip_onto_quad(img, plate_right, [(406, 408), (772, 406), (772, 433), (406, 434)])
    kb = save_dual(img, "hegazy_scania_truck_head")
    print(f"hegazy_scania_truck_head updated: {kb:.1f} KB")


def update_hero_images():
    # Real tow truck hero background (1376x768) for RTL site:
    # Dark obsidian right half (where H1 & CTAs sit), real illuminated flatbed tow truck carrying Lamborghini on left half!
    W, H = 1376, 768
    canvas = Image.new("RGBA", (W, H), (11, 15, 23, 255))

    truck = get_src("hegazy_lamborghini_night.webp").convert("RGBA")
    # Crop vertically centered around the truck bed + supercar + emergency lights
    tw, th = truck.size  # 768x1024
    # Crop square-ish landscape section y=140..840 -> 768x700
    truck_crop = truck.crop((0, 150, tw, 870)).resize((860, H), Image.Resampling.LANCZOS)
    canvas.paste(truck_crop, (0, 0))

    # Secondary subtle accent from cupra/flatbed on far right bottom under heavy dark veil (optional depth)
    # Smooth RTL gradient overlay: left stays punchy/visible (min dark 28% at x=0..460), fades smoothly into #0B0F17 by x=780..1376
    grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    px = grad.load()
    for x in range(W):
        # x from 0 (left, truck side) to W (right, RTL headline side)
        if x < 420:
            alpha = int(45 + (x / 420.0) * 35)
        elif x < 840:
            t = (x - 420) / 420.0
            # smoothstep
            s = t * t * (3 - 2 * t)
            alpha = int(80 + s * 172)
        else:
            alpha = 252
        for y in range(H):
            # slight dark vignette top/bottom for edge polish
            vy = 0
            if y < 90:
                vy = int((90 - y) * 1.1)
            elif y > H - 110:
                vy = int((y - (H - 110)) * 1.3)
            a = min(255, alpha + vy)
            px[x, y] = (11, 15, 23, a)

    canvas.alpha_composite(grad)

    # Subtle warm amber/red emergency flare glow over truck upper lights on left
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gdraw = ImageDraw.Draw(glow)
    gdraw.ellipse([(-80, -80), (420, 320)], fill=(245, 158, 11, 24))
    glow = glow.filter(ImageFilter.GaussianBlur(50))
    canvas.alpha_composite(glow)

    kb = save_dual(canvas, "hero_rescue_bg", quality_webp=84)
    mobile = canvas.resize((720, 402), Image.Resampling.LANCZOS).convert("RGB")
    mob_path = os.path.join(IMG_DIR, "hero_rescue_mobile.webp")
    mobile.save(mob_path, "WEBP", quality=82, method=6)
    kb_m = os.path.getsize(mob_path) / 1024.0
    print(f"hero_rescue_bg updated: {kb:.1f} KB, mobile: {kb_m:.1f} KB")


def update_og_banner():
    W, H = 1200, 630
    canvas = Image.new("RGBA", (W, H), (11, 15, 23, 255))

    truck = get_src("hegazy_lamborghini_night.webp").convert("RGBA")
    truck_crop = truck.crop((0, 140, 768, 860)).resize((680, H), Image.Resampling.LANCZOS)
    canvas.paste(truck_crop, (0, 0))

    # Gradient right-to-left
    grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    px = grad.load()
    for x in range(W):
        if x < 340:
            alpha = 35
        elif x < 680:
            t = (x - 340) / 340.0
            s = t * t * (3 - 2 * t)
            alpha = int(35 + s * 218)
        else:
            alpha = 253
        for y in range(H):
            px[x, y] = (11, 15, 23, alpha)
    canvas.alpha_composite(grad)

    draw = ImageDraw.Draw(canvas)
    # Amber accent bar on right edge
    draw.rectangle([(W - 14, 0), (W, H)], fill=(245, 158, 11, 255))
    # Subtle top & bottom framing line
    draw.rectangle([(0, 0), (W, 5)], fill=(220, 38, 38, 220))

    # Logo
    logo = Image.open(os.path.join(IMG_DIR, "logo_sm.png")).convert("RGBA").resize((104, 104), Image.Resampling.LANCZOS)
    draw.ellipse([(1032, 50), (1144, 162)], fill=(245, 158, 11, 255))
    canvas.paste(logo, (1036, 54), logo)

    f_badge = ImageFont.truetype(FONT_BOLD, 21)
    f_h1 = ImageFont.truetype(FONT_BOLD, 52)
    f_sub = ImageFont.truetype(FONT_BOLD, 27)
    f_trust = ImageFont.truetype(FONT_BOLD, 23)
    f_num = ImageFont.truetype(FONT_ARIAL_B, 40)

    # Top badge next to logo on translucent pill layer
    pill_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pdraw = ImageDraw.Draw(pill_layer)
    t1 = ar("الأسطول الهيدروليكي السريع • 24 ساعة")
    b1 = pdraw.textbbox((0, 0), t1, font=f_badge)
    pw1 = (b1[2] - b1[0]) + 46
    pdraw.rounded_rectangle([(1012 - pw1, 74), (1012, 124)], radius=22, fill=(15, 23, 42, 225), outline=(245, 158, 11, 220), width=2)
    canvas.alpha_composite(pill_layer)
    draw = ImageDraw.Draw(canvas)
    draw.text((1012 - 23 - (b1[2] - b1[0]), 86), t1, font=f_badge, fill=(252, 211, 77, 255))

    # Brand Headline
    t2 = ar("أوناش إنقاذ أولاد حجازي")
    b2 = draw.textbbox((0, 0), t2, font=f_h1)
    draw.text((1142 - (b2[2] - b2[0]), 185), t2, font=f_h1, fill=(255, 255, 255, 255))

    # Geo Subtitle
    t3 = ar("مدينة العبور • شرق القاهرة • الطريق الدائري")
    b3 = draw.textbbox((0, 0), t3, font=f_sub)
    draw.text((1142 - (b3[2] - b3[0]), 272), t3, font=f_sub, fill=(226, 232, 240, 255))

    # Trust Hook
    t4 = ar("وصول في 8 - 12 دقيقة • بدون إكرامية • سطحة مغلقة")
    b4 = draw.textbbox((0, 0), t4, font=f_trust)
    draw.text((1142 - (b4[2] - b4[0]), 338), t4, font=f_trust, fill=(52, 211, 153, 255))

    # Big CTA Pill with real active phone numbers
    draw.rounded_rectangle([(520, 428), (1142, 528)], radius=24, fill=(220, 38, 38, 255), outline=(251, 191, 36, 255), width=3)
    num_str = "01032194206  |  01283038303"
    bn = draw.textbbox((0, 0), num_str, font=f_num)
    nx = 520 + (622 - (bn[2] - bn[0])) // 2
    draw.text((nx, 456), num_str, font=f_num, fill=(255, 255, 255, 255))

    kb = save_dual(canvas, "og_banner", quality_webp=85)
    print(f"og_banner updated: {kb:.1f} KB")


if __name__ == "__main__":
    update_red_truck_branding()
    update_red_truck_heavy()
    update_scania_truck_head()
    update_hero_images()
    update_og_banner()
