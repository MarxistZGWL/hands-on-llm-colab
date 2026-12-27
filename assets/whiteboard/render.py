"""将 assets/whiteboard/*.html 渲染为 2x 高清 PNG（依赖本地 Chrome 与 Pillow）。"""

import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageChops

CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
STAGE_BG_RGB = (255, 255, 255)  # 与 whiteboard.css 中 --stage-bg (#ffffff) 一致，避免圆角外沿残留底色


def render_html_to_png(html_path: Path, png_path: Path, pad: int = 16) -> tuple[int, int]:
    html_abs = html_path.resolve()
    raw_png = png_path.with_suffix(".raw.png")

    cmd = [
        CHROME_BIN,
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        "--force-device-scale-factor=2",
        "--window-size=1120,1400",
        f"--screenshot={raw_png}",
        html_abs.as_uri(),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    img = Image.open(raw_png).convert("RGB")
    bg = Image.new("RGB", img.size, STAGE_BG_RGB)
    diff = ImageChops.difference(img, bg)
    bbox = diff.getbbox()
    if bbox is None:
        raise RuntimeError(f"Rendered empty image for {html_path}")

    cropped = img.crop(bbox)
    out = Image.new("RGB", (cropped.width + pad * 2, cropped.height + pad * 2), (255, 255, 255))
    out.paste(cropped, (pad, pad))
    out.save(png_path, format="PNG", optimize=True)
    raw_png.unlink(missing_ok=True)
    return out.size


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python render.py <diagram.html> [output.png]")
        sys.exit(1)
    src = Path(sys.argv[1])
    dst = Path(sys.argv[2]) if len(sys.argv) >= 3 else src.with_suffix(".png")
    size = render_html_to_png(src, dst)
    print(f"Rendered {src.name} -> {dst} ({size[0]}x{size[1]}, {dst.stat().st_size} bytes)")
