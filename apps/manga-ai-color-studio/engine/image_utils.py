from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional, Tuple

from PIL import Image, ImageEnhance, ImageOps


@dataclass(frozen=True)
class PreparedImage:
    image: Image.Image
    original_size: Tuple[int, int]
    working_size: Tuple[int, int]


def open_rgb(path: str | Path) -> Image.Image:
    """Open an image safely and return an RGB copy with EXIF orientation applied."""
    p = Path(path)
    if not p.is_file():
        raise FileNotFoundError(f"找不到图片：{p}")
    with Image.open(p) as im:
        oriented = ImageOps.exif_transpose(im)
        if oriented.mode in ("RGBA", "LA") or "transparency" in oriented.info:
            rgba = oriented.convert("RGBA")
            background = Image.new("RGBA", rgba.size, (255, 255, 255, 255))
            return Image.alpha_composite(background, rgba).convert("RGB")
        return oriented.convert("RGB")


def _round_to_multiple(value: float, multiple: int = 8) -> int:
    result = max(multiple * 8, int(round(value / multiple) * multiple))
    return result


def prepare_for_sd(image: Image.Image, max_edge: int = 768) -> PreparedImage:
    """Resize proportionally to a diffusion-friendly size (multiples of 8)."""
    if max_edge not in (512, 640, 768):
        raise ValueError("max_edge 仅支持 512、640 或 768")

    source = image.convert("RGB")
    original_size = source.size
    w, h = original_size
    scale = min(1.0, max_edge / float(max(w, h)))
    new_w = _round_to_multiple(w * scale)
    new_h = _round_to_multiple(h * scale)

    # Avoid rounding unexpectedly making the long edge exceed the selected cap.
    while max(new_w, new_h) > max_edge:
        if new_w >= new_h:
            new_w -= 8
        else:
            new_h -= 8
    new_w = max(64, new_w)
    new_h = max(64, new_h)

    working = source.resize((new_w, new_h), Image.Resampling.LANCZOS)
    return PreparedImage(working, original_size, (new_w, new_h))


def make_lineart_control(image: Image.Image) -> Image.Image:
    """Prepare a clean 3-channel line-art condition for ControlNet."""
    gray = ImageOps.grayscale(image)
    gray = ImageOps.autocontrast(gray, cutoff=0.5)
    # Keep black strokes on a white paper background, matching common lineart maps.
    return gray.convert("RGB")


def resize_reference(image: Image.Image, max_edge: int = 768) -> Image.Image:
    """Keep reference aspect ratio; the IP-Adapter image processor handles its crop."""
    source = image.convert("RGB")
    w, h = source.size
    scale = min(1.0, max_edge / float(max(w, h)))
    if scale < 1.0:
        source = source.resize((max(64, int(w * scale)), max(64, int(h * scale))), Image.Resampling.LANCZOS)
    return source


def restore_original_ink(
    generated: Image.Image,
    original: Image.Image,
    strength: float = 0.45,
    threshold: int = 238,
    gamma: float = 1.2,
) -> Image.Image:
    """Blend original dark strokes over generated color as an optional finishing pass.

    This is not the AI colorizer itself. It is a conservative post-process which can
    improve lettering/ink readability if the generated composition remains aligned.
    If the AI moves contours, this can create doubled lines; lower strength or disable it.
    """
    import numpy as np

    if not 0.0 <= strength <= 1.0:
        raise ValueError("strength 必须在 0 到 1 之间")
    if not 1 <= threshold <= 255:
        raise ValueError("threshold 必须在 1 到 255 之间")
    if gamma <= 0:
        raise ValueError("gamma 必须大于 0")

    base = generated.convert("RGB")
    ink = original.convert("L")
    if ink.size != base.size:
        ink = ink.resize(base.size, Image.Resampling.LANCZOS)

    base_arr = np.asarray(base, dtype=np.float32)
    gray = np.asarray(ink, dtype=np.float32)
    darkness = np.clip((threshold - gray) / float(threshold), 0.0, 1.0)
    alpha = (darkness ** gamma) * float(strength)
    # Multiply blend: white paper leaves generated colors unchanged; dark ink restores them.
    factor = (1.0 - alpha)[..., None]
    out = np.clip(base_arr * factor, 0, 255).astype(np.uint8)
    return Image.fromarray(out, mode="RGB")


def fit_preview(image: Optional[Image.Image], box: Tuple[int, int]) -> Optional[Image.Image]:
    if image is None:
        return None
    result = image.copy().convert("RGB")
    result.thumbnail(box, Image.Resampling.LANCZOS)
    return result
