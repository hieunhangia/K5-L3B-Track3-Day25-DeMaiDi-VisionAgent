"""Bước 6 — Visual overlay: Gold box (xanh lá) + Predicted box (đỏ)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

GOLD_COLOR = (0, 200, 0)
PRED_COLOR = (230, 0, 0)


def norm1000_to_pixels(box, img_w: int, img_h: int) -> list[int]:
    """[xmin, ymin, xmax, ymax] 0–1000 -> pixel của ảnh kích thước (img_w, img_h)."""
    x1, y1, x2, y2 = map(float, box)
    return [
        int(round(x1 / 1000.0 * img_w)),
        int(round(y1 / 1000.0 * img_h)),
        int(round(x2 / 1000.0 * img_w)),
        int(round(y2 / 1000.0 * img_h)),
    ]


def draw_overlay(image_path, gold_box, pred_box, out_path, caption: str = "") -> Path:
    """Vẽ gold (xanh lá) và pred (đỏ) lên ảnh gốc, lưu PNG vào out_path.

    - gold_box / pred_box: box 0–1000 hoặc None (bỏ qua box None).
    - Độ dày nét tỉ lệ với kích thước ảnh (≥ 3 px), có nhãn "GOLD"/"PRED".
    - caption (tuỳ chọn) in ở góc trên trái trên nền đen.
    """
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(image_path) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        w, h = im.size
        draw = ImageDraw.Draw(im)
        width = max(3, int(round(min(w, h) * 0.005)))
        font = ImageFont.load_default()

        for box, color, label in ((gold_box, GOLD_COLOR, "GOLD"), (pred_box, PRED_COLOR, "PRED")):
            if box is None:
                continue
            px = norm1000_to_pixels(box, w, h)
            draw.rectangle(px, outline=color, width=width)
            tx, ty = px[0], max(0, px[1] - 14)
            draw.rectangle([tx, ty, tx + len(label) * 7 + 4, ty + 14], fill=color)
            draw.text((tx + 2, ty + 1), label, fill=(255, 255, 255), font=font)

        if caption:
            draw.rectangle([0, 0, min(w, len(caption) * 7 + 12), 18], fill=(0, 0, 0))
            draw.text((4, 3), caption, fill=(255, 255, 255), font=font)

        im.save(out_path, format="PNG")
    return out_path
