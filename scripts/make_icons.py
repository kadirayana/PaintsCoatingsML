"""
Uygulama ikonunu (.ico/.png) ve açılış ekranı görselini üretir.
Çalıştırma: python scripts/make_icons.py   (Pillow gerekir; çıktılar assets/icons altına yazılır)
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets', 'icons')
BLUE, TEAL, WHITE = (21, 101, 192), (0, 150, 136), (255, 255, 255)


def draw_icon(size=1024) -> Image.Image:
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    # Dikey mavi→turkuaz geçişli yuvarlak kare
    grad = Image.new('RGBA', (size, size))
    gd = ImageDraw.Draw(grad)
    for y in range(size):
        k = y / (size - 1)
        gd.line([(0, y), (size, y)], fill=tuple(int(BLUE[i] + (TEAL[i] - BLUE[i]) * k) for i in range(3)) + (255,))
    mask = Image.new('L', (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, size - 1, size - 1], radius=int(size * 0.22), fill=255)
    img.paste(grad, (0, 0), mask)

    d = ImageDraw.Draw(img)
    # Boya damlası: üstte sivri uç, altta daire
    cx, r = size * 0.5, size * 0.23
    cy = size * 0.60
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE)
    d.polygon([(cx, size * 0.16), (cx - r * 0.92, cy - r * 0.38), (cx + r * 0.92, cy - r * 0.38)], fill=WHITE)
    # Damlanın içinde üç renk noktası (formülasyon/karışım)
    for (ox, oy, col) in [(-0.38, 0.12, BLUE), (0.0, -0.22, (255, 179, 0)), (0.38, 0.12, TEAL)]:
        pr = r * 0.2
        px, py = cx + ox * r, cy + oy * r
        d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=col)
    return img


def font(size, bold=False):
    names = ['DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf', 'arialbd.ttf' if bold else 'arial.ttf']
    for name in names:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def main():
    os.makedirs(OUT, exist_ok=True)
    icon = draw_icon()
    icon.resize((256, 256), Image.LANCZOS).save(os.path.join(OUT, 'app_icon.png'))
    icon.save(os.path.join(OUT, 'app_icon.ico'),
              sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])

    import sys
    sys.path.insert(0, ROOT)
    from src.version import APP_NAME, VERSION, COPYRIGHT
    w, h = 600, 260
    splash = Image.new('RGB', (w, h), (30, 30, 30))
    d = ImageDraw.Draw(splash)
    d.rectangle([0, h - 6, w, h], fill=TEAL)
    splash.paste(icon.resize((140, 140), Image.LANCZOS), (36, 50), icon.resize((140, 140), Image.LANCZOS))
    d.text((200, 70), APP_NAME, font=font(26, bold=True), fill=WHITE)
    d.text((200, 112), f'Sürüm {VERSION}', font=font(16), fill=(170, 170, 170))
    d.text((200, 150), 'Yükleniyor…', font=font(18), fill=(200, 200, 200))
    d.text((200, 205), COPYRIGHT, font=font(15), fill=(150, 150, 150))
    splash.save(os.path.join(OUT, 'splash.png'))
    print('ikon ve açılış ekranı üretildi:', OUT)


if __name__ == '__main__':
    main()
