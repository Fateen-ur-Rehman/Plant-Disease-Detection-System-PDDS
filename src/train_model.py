"""Simple offline CPU trainer that builds models/plant_disease_model.npz from dataset/."""

from __future__ import annotations

import time
from pathlib import Path

import cv2
import numpy as np

from src.config import Config
from src.image_utils import extract_leaf_features

EXPECTED_CLASSES = (
    "Pepper__bell___Bacterial_spot", "Pepper__bell___healthy",
    "Potato___Early_blight", "Potato___Late_blight", "Potato___healthy",
    "Tomato_Bacterial_spot", "Tomato_Early_blight", "Tomato_Late_blight",
    "Tomato_Leaf_Mold", "Tomato_Septoria_leaf_spot",
    "Tomato_Spider_mites_Two_spotted_spider_mite", "Tomato__Target_Spot",
    "Tomato__Tomato_YellowLeaf__Curl_Virus", "Tomato__Tomato_mosaic_virus",
    "Tomato_healthy",
)


def load_split(split_dir: Path, class_names: list[str]) -> tuple[np.ndarray, np.ndarray]:
    """Read images from train/val/test using fast OpenCV decoding and extract features."""
    X_list: list[np.ndarray] = []
    y_list: list[int] = []

    for idx, cls_name in enumerate(class_names):
        cls_dir = split_dir / cls_name
        for img_path in sorted(cls_dir.iterdir()):
            if not img_path.is_file():
                continue
            bgr = cv2.imread(str(img_path))
            if bgr is None:
                continue
            rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
            X_list.append(extract_leaf_features(rgb))
            y_list.append(idx)

    return np.vstack(X_list).astype(np.float32), np.array(y_list, dtype=np.int64)


def softmax(logits: np.ndarray) -> np.ndarray:
    shifted = logits - np.max(logits, axis=1, keepdims=True)
    exp_vals = np.exp(shifted)
    return exp_vals / (np.sum(exp_vals, axis=1, keepdims=True) + 1e-9)


def predict_probs(X_norm: np.ndarray, w: dict[str, np.ndarray]) -> np.ndarray:
    a1 = np.maximum(0.0, X_norm @ w["W1"] + w["b1"])
    a2 = np.maximum(0.0, a1 @ w["W2"] + w["b2"])
    return softmax(a2 @ w["W3"] + w["b3"])


def train() -> None:
    t0 = time.time()
    class_names = sorted(d.name for d in (Config.DATASET_DIR / "train").iterdir() if d.is_dir())
    if tuple(class_names) != EXPECTED_CLASSES:
        raise ValueError("Training class folders must match DATASET.md to preserve predictor label order.")
    for split in ("val", "test"):
        actual = sorted(d.name for d in (Config.DATASET_DIR / split).iterdir() if d.is_dir())
        if tuple(actual) != EXPECTED_CLASSES:
            raise ValueError(f"{split} class folders must match DATASET.md.")
    num_classes = len(class_names)

    print(f"Loading dataset ({num_classes} classes)...")
    X_train, y_train = load_split(Config.DATASET_DIR / "train", class_names)
    X_val, y_val = load_split(Config.DATASET_DIR / "val", class_names)
    X_test, y_test = load_split(Config.DATASET_DIR / "test", class_names)
    print(f"Features extracted in {time.time() - t0:.1f}s -> train={len(y_train)}, val={len(y_val)}, test={len(y_test)}")

    mean = X_train.mean(axis=0, keepdims=True)
    std = X_train.std(axis=0, keepdims=True) + 1e-6
    X_tr, X_va, X_te = (X_train - mean) / std, (X_val - mean) / std, (X_test - mean) / std

    rng = np.random.default_rng(42)
    in_dim, h1, h2 = X_tr.shape[1], 256, 128

    counts = np.bincount(y_train, minlength=num_classes).astype(np.float32)
    class_weights = np.clip(np.sqrt(counts.max() / np.maximum(counts, 1.0)), 1.0, 3.0)

    params = {
        "W1": (rng.standard_normal((in_dim, h1)) * np.sqrt(2.0 / in_dim)).astype(np.float32),
        "b1": np.zeros((1, h1), dtype=np.float32),
        "W2": (rng.standard_normal((h1, h2)) * np.sqrt(2.0 / h1)).astype(np.float32),
        "b2": np.zeros((1, h2), dtype=np.float32),
        "W3": (rng.standard_normal((h2, num_classes)) * np.sqrt(2.0 / h2)).astype(np.float32),
        "b3": np.zeros((1, num_classes), dtype=np.float32),
    }
    m = {k: np.zeros_like(v) for k, v in params.items()}
    v = {k: np.zeros_like(v) for k, v in params.items()}

    best_val, best_params = -1.0, {k: val.copy() for k, val in params.items()}
    epochs, batch_size, lr, wd, step = 45, 256, 1.5e-3, 5e-4, 0

    for epoch in range(1, epochs + 1):
        perm = rng.permutation(len(X_tr))
        cur_lr = lr * (0.2 + 0.8 * 0.5 * (1.0 + np.cos(np.pi * (epoch - 1) / epochs)))
        for start in range(0, len(X_tr), batch_size):
            idx = perm[start : start + batch_size]
            xb, yb = X_tr[idx], y_train[idx]
            bs = len(xb)

            z1 = xb @ params["W1"] + params["b1"]
            d1 = (rng.random((bs, h1)) > 0.15).astype(np.float32) / 0.85
            a1 = np.maximum(0.0, z1) * d1

            z2 = a1 @ params["W2"] + params["b2"]
            d2 = (rng.random((bs, h2)) > 0.15).astype(np.float32) / 0.85
            a2 = np.maximum(0.0, z2) * d2

            probs = softmax(a2 @ params["W3"] + params["b3"])
            dlogits = probs
            dlogits[np.arange(bs), yb] -= 1.0
            dlogits = (dlogits * class_weights[yb][:, None]) / bs

            grads = {
                "W3": a2.T @ dlogits + wd * params["W3"],
                "b3": dlogits.sum(axis=0, keepdims=True),
            }
            dz2 = (dlogits @ params["W3"].T) * d2 * (z2 > 0)
            grads["W2"] = a1.T @ dz2 + wd * params["W2"]
            grads["b2"] = dz2.sum(axis=0, keepdims=True)
            dz1 = (dz2 @ params["W2"].T) * d1 * (z1 > 0)
            grads["W1"] = xb.T @ dz1 + wd * params["W1"]
            grads["b1"] = dz1.sum(axis=0, keepdims=True)

            step += 1
            for k in params:
                m[k] = 0.9 * m[k] + 0.1 * grads[k]
                v[k] = 0.999 * v[k] + 0.001 * (grads[k] ** 2)
                m_hat = m[k] / (1.0 - 0.9**step)
                v_hat = v[k] / (1.0 - 0.999**step)
                params[k] -= cur_lr * m_hat / (np.sqrt(v_hat) + 1e-8)

        val_acc = float(np.mean(np.argmax(predict_probs(X_va, params), axis=1) == y_val))
        if val_acc > best_val:
            best_val = val_acc
            best_params = {k: val.copy() for k, val in params.items()}
        if epoch in (1, 15, 30, epochs):
            print(f"Epoch {epoch:02d}/{epochs} - Val Accuracy: {val_acc*100:.2f}%")

    test_acc = float(np.mean(np.argmax(predict_probs(X_te, best_params), axis=1) == y_test))
    Config.MODELS_DIR.mkdir(parents=True, exist_ok=True)
    np.savez(
        Config.MODEL_PATH,
        mean=mean.astype(np.float32),
        std=std.astype(np.float32),
        val_accuracy_pct=np.array([round(best_val * 100, 2)], dtype=np.float32),
        test_accuracy_pct=np.array([round(test_acc * 100, 2)], dtype=np.float32),
        **best_params,
    )
    print(f"Saved {Config.MODEL_PATH} | Val: {best_val*100:.2f}% | Test: {test_acc*100:.2f}% | Total time: {time.time()-t0:.1f}s")


if __name__ == "__main__":
    train()
