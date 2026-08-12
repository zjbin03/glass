"""Generate PWA icons: pink circular background + eyeglasses symbol."""
from PIL import Image, ImageDraw

COLOR_BG = (255, 59, 130)  # #FF3B82
COLOR_WHITE = (255, 255, 255)

def draw_glasses(draw, cx, cy, size):
    """Draw simple flat eyeglasses icon."""
    # Scale factor
    s = size / 96
    # Left lens (circle)
    lx, ly = int(cx - 28 * s), int(cy - 6 * s)
    lr = int(24 * s)
    draw.ellipse([lx - lr, ly - lr, lx + lr, ly + lr], outline=COLOR_WHITE, width=int(4.5 * s))
    # Right lens (circle)
    rx, ry = int(cx + 28 * s), int(cy - 6 * s)
    rr = int(24 * s)
    draw.ellipse([rx - rr, ry - rr, rx + rr, ry + rr], outline=COLOR_WHITE, width=int(4.5 * s))
    # Bridge (connecting line with slight arc)
    draw.arc(
        [lx, int(cy - 30 * s), rx, int(cy - 2 * s)],
        start=150, end=210, fill=COLOR_WHITE, width=int(4 * s)
    )
    # Temple arms
    draw.line([lx - lr, ly, int(cx - 52 * s), int(cy - 12 * s)], fill=COLOR_WHITE, width=int(4 * s))
    draw.line([rx + rr, ry, int(cx + 52 * s), int(cy - 12 * s)], fill=COLOR_WHITE, width=int(4 * s))

def generate_icon(size, filename):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    margin = int(size * 0.08)
    r = (size // 2) - margin
    # Pink circle background
    draw.ellipse([margin, margin, size - margin, size - margin], fill=COLOR_BG)
    # Glasses icon
    draw_glasses(draw, size // 2, size // 2, size)
    img.save(filename, "PNG")
    print(f"Generated {filename} ({size}x{size})")

generate_icon(192, "C:/Users/86177/Desktop/眼镜管理/icon-192.png")
generate_icon(512, "C:/Users/86177/Desktop/眼镜管理/icon-512.png")
