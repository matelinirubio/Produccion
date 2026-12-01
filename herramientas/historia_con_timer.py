"""Versión con timer de la historia H_BARRITAS_BF (1080x1920). Uso: base.jpg fonts_dir out_dir"""
import math
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASE, FONTS, OUT = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
OUT.mkdir(parents=True, exist_ok=True)
POP = lambda w: str(FONTS / f"fontsource-poppins/package/files/poppins-latin-{w}-normal.woff")
DARK = (4, 72, 52)
LIME = (205, 253, 177)
BOX = (240, 255, 228)
W, H = 1080, 1920

VARIANTS = [  # nombre, horas restantes, etiqueta
    ("timer_12h", 12, "SOLO HOY · TERMINA EN"),
    ("timer_6h", 6, "SOLO HOY · TERMINA EN"),
    ("timer_3h", 3, "SOLO HOY · TERMINA EN"),
    ("timer_1h", 1, "ÚLTIMA HORA · TERMINA EN"),
]


def stopwatch(d, cx, cy, r, col):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=5)
    d.rectangle([cx - 5, cy - r - 9, cx + 5, cy - r - 2], fill=col)
    d.line([(cx, cy), (cx, cy - r + 7)], fill=col, width=5)
    d.line([(cx, cy), (cx + r * 0.5, cy + r * 0.2)], fill=col, width=5)


def make(name, hours, label):
    src = Image.open(BASE).convert("RGB").resize((W, H), Image.LANCZOS)
    # Se baja la foto 70 px (abajo sobra fondo lila) y se alarga la franja verde
    SHIFT, EDGE = 70, 854
    img = src.copy()
    img.paste(src.crop((0, EDGE, W, H - SHIFT)), (0, EDGE + SHIFT))
    ImageDraw.Draw(img).rectangle([0, 846, W, EDGE + SHIFT - 1], fill=(199, 249, 152))
    img = img.convert("RGBA")
    cx0, cx1, cy0, cy1 = 150, 930, 768, 1018
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([cx0 + 4, cy0 + 12, cx1 + 4, cy1 + 12], 38, fill=(0, 0, 0, 80))
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([cx0, cy0, cx1, cy1], 38, fill=DARK)
    # etiqueta con cronómetro
    fl = ImageFont.truetype(POP(700), 31)
    tw = fl.getlength(label)
    total = 40 + 14 + tw
    x = (W - total) / 2
    stopwatch(d, x + 20, cy0 + 42, 17, LIME)
    b = fl.getbbox(label)
    d.text((x + 54, cy0 + 42 - (b[1] + b[3]) / 2), label, font=fl, fill=LIME)
    # dígitos
    fd = ImageFont.truetype(POP(800), 86)
    fs = ImageFont.truetype(POP(600), 21)
    vals = [f"{hours:02d}", "00", "00"]
    labs = ["HORAS", "MIN", "SEG"]
    bw, bh, gap = 176, 112, 58
    bx0 = (W - (3 * bw + 2 * gap)) / 2
    by0 = cy0 + 78
    for i, (v, l) in enumerate(zip(vals, labs)):
        bx = bx0 + i * (bw + gap)
        d.rounded_rectangle([bx, by0, bx + bw, by0 + bh], 22, fill=BOX)
        d.line([(bx + 10, by0 + bh / 2), (bx + bw - 10, by0 + bh / 2)], fill=(214, 236, 200), width=2)
        bb = fd.getbbox(v)
        d.text((bx + (bw - (bb[2] - bb[0])) / 2 - bb[0], by0 + (bh - (bb[3] - bb[1])) / 2 - bb[1]), v, font=fd, fill=DARK)
        lb = fs.getbbox(l)
        d.text((bx + (bw - (lb[2] - lb[0])) / 2 - lb[0], by0 + bh + 9), l, font=fs, fill=LIME)
        if i < 2:
            cx = bx + bw + gap / 2
            for dy in (-20, 20):
                d.ellipse([cx - 8, by0 + bh / 2 + dy - 8, cx + 8, by0 + bh / 2 + dy + 8], fill=LIME)
    out = OUT / f"H_BARRITAS_BF_{name}.jpg"
    img.convert("RGB").save(out, quality=90, optimize=True)
    return out


if __name__ == "__main__":
    for v in VARIANTS:
        o = make(*v)
        print(o.name, o.stat().st_size // 1024, "KB")
