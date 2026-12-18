"""Image loading (any format) and lightweight leaf feature extraction for CPU inference."""

from __future__ import annotations

import io
from pathlib import Path
from typing import BinaryIO, Union

import cv2
import numpy as np
from PIL import Image, ImageOps, UnidentifiedImageError


def load_image_rgb(source: Union[str, Path, bytes, BinaryIO]) -> np.ndarray:
    """Decode any uploaded image format (JPG, PNG, WEBP, BMP, TIFF, GIF) into RGB uint8."""
    if isinstance(source, (str, Path)):
        raw_bytes = Path(source).read_bytes()
    elif isinstance(source, bytes):
        raw_bytes = source
    else:
        raw_bytes = source.read()

    if not raw_bytes:
        raise ValueError("Uploaded file is empty.")

    try:
        with Image.open(io.BytesIO(raw_bytes)) as img:
            if img.width * img.height > 25_000_000:
                raise ValueError("Image exceeds the 25 megapixel limit.")
            if getattr(img, "is_animated", False):
                img.seek(0)
            img = ImageOps.exif_transpose(img)
            if img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info):
                bg = Image.new("RGB", img.size, (255, 255, 255))
                rgba = img.convert("RGBA")
                bg.paste(rgba, mask=rgba.split()[3])
                return np.asarray(bg, dtype=np.uint8)
            return np.asarray(img.convert("RGB"), dtype=np.uint8)
    except Image.DecompressionBombError as exc:
        raise ValueError("Image exceeds the safe pixel limit.") from exc
    except (UnidentifiedImageError, OSError):
        arr = np.frombuffer(raw_bytes, dtype=np.uint8)
        bgr = cv2.imdecode(arr, cv2.IMREAD_COLOR)
        if bgr is None:
            raise ValueError(
                "Unsupported or corrupted image. Please upload JPG, PNG, WEBP, BMP, TIFF, or GIF."
            )
        if bgr.shape[0] * bgr.shape[1] > 25_000_000:
            raise ValueError("Image exceeds the 25 megapixel limit.")
        return cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)


def extract_leaf_features(rgb_image: np.ndarray) -> np.ndarray:
    """Extract compact color, pathology-ratio, and texture features for fast CPU classification."""
    resized = cv2.resize(rgb_image, (128, 128), interpolation=cv2.INTER_AREA)
    hsv = cv2.cvtColor(resized, cv2.COLOR_RGB2HSV)
    lab = cv2.cvtColor(resized, cv2.COLOR_RGB2LAB)
    gray = cv2.cvtColor(resized, cv2.COLOR_RGB2GRAY)

    features = []

    # Global HSV color histogram
    hist_hsv = cv2.calcHist([hsv], [0, 1, 2], None, [8, 4, 4], [0, 180, 0, 256, 0, 256]).flatten()
    features.append((hist_hsv / (hist_hsv.sum() + 1e-6)).astype(np.float32))

    # Center leaf crop HSV histogram
    hist_center = cv2.calcHist([hsv[32:96, 32:96]], [0, 1, 2], None, [6, 3, 3], [0, 180, 0, 256, 0, 256]).flatten()
    features.append((hist_center / (hist_center.sum() + 1e-6)).astype(np.float32))

    # 2x2 grid RGB and Lab mean/std
    for r0, r1 in ((0, 64), (64, 128)):
        for c0, c1 in ((0, 64), (64, 128)):
            p_rgb = resized[r0:r1, c0:c1].astype(np.float32) / 255.0
            p_lab = lab[r0:r1, c0:c1].astype(np.float32) / 255.0
            features.extend([p_rgb.mean((0, 1)), p_rgb.std((0, 1)), p_lab.mean((0, 1)), p_lab.std((0, 1))])

    # Plant health & lesion color ratios (green vs yellow/brown/dark/white mold)
    h, s, v = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
    n_px = float(h.size)
    healthy_green = np.sum((h >= 35) & (h <= 85) & (s >= 40) & (v >= 40)) / n_px
    yellow_spot = np.sum((h >= 18) & (h < 35) & (s >= 40) & (v >= 50)) / n_px
    brown_spot = np.sum((h >= 5) & (h < 22) & (s >= 35) & (v >= 20) & (v < 180)) / n_px
    dark_lesion = np.sum((v < 60) & (s > 25)) / n_px
    white_mold = np.sum((s < 35) & (v > 180)) / n_px
    exg = (2.0 * resized[:, :, 1].astype(np.float32) - resized[:, :, 0] - resized[:, :, 2]) / 255.0
    features.append(
        np.array(
            [healthy_green, yellow_spot, brown_spot, dark_lesion, white_mold, float(exg.mean()), float(exg.std())],
            dtype=np.float32,
        )
    )

    # Edge and texture features
    gx = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(gray, cv2.CV_32F, 0, 1, ksize=3)
    mag = np.sqrt(gx * gx + gy * gy)
    lap = np.abs(cv2.Laplacian(gray, cv2.CV_32F, ksize=3))
    gray_hist = cv2.calcHist([gray], [0], None, [8], [0, 256]).flatten()
    features.append((gray_hist / (gray_hist.sum() + 1e-6)).astype(np.float32))
    features.append(
        np.array(
            [float(mag.mean() / 255.0), float(mag.std() / 255.0), float(lap.mean() / 255.0), float(lap.std() / 255.0)],
            dtype=np.float32,
        )
    )

    return np.concatenate(features).astype(np.float32)
