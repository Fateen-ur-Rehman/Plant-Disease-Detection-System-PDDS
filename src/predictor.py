"""Offline leaf disease predictor using models/plant_disease_model.npz."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np

from src.config import Config
from src.image_utils import extract_leaf_features, load_image_rgb

# Alphabetical folder order matching dataset/train/
PLANT_CLASSES: list[dict[str, Any]] = [
    {"plant": "Bell Pepper", "condition": "Bacterial Spot", "is_healthy": False, "display_name": "Bell Pepper - Bacterial Spot"},
    {"plant": "Bell Pepper", "condition": "Healthy", "is_healthy": True, "display_name": "Bell Pepper (Healthy)"},
    {"plant": "Potato", "condition": "Early Blight", "is_healthy": False, "display_name": "Potato - Early Blight"},
    {"plant": "Potato", "condition": "Late Blight", "is_healthy": False, "display_name": "Potato - Late Blight"},
    {"plant": "Potato", "condition": "Healthy", "is_healthy": True, "display_name": "Potato (Healthy)"},
    {"plant": "Tomato", "condition": "Bacterial Spot", "is_healthy": False, "display_name": "Tomato - Bacterial Spot"},
    {"plant": "Tomato", "condition": "Early Blight", "is_healthy": False, "display_name": "Tomato - Early Blight"},
    {"plant": "Tomato", "condition": "Late Blight", "is_healthy": False, "display_name": "Tomato - Late Blight"},
    {"plant": "Tomato", "condition": "Leaf Mold", "is_healthy": False, "display_name": "Tomato - Leaf Mold"},
    {"plant": "Tomato", "condition": "Septoria Leaf Spot", "is_healthy": False, "display_name": "Tomato - Septoria Leaf Spot"},
    {"plant": "Tomato", "condition": "Two-Spotted Spider Mites", "is_healthy": False, "display_name": "Tomato - Two-Spotted Spider Mites"},
    {"plant": "Tomato", "condition": "Target Spot", "is_healthy": False, "display_name": "Tomato - Target Spot"},
    {"plant": "Tomato", "condition": "Tomato Yellow Leaf Curl Virus", "is_healthy": False, "display_name": "Tomato - Tomato Yellow Leaf Curl Virus"},
    {"plant": "Tomato", "condition": "Tomato Mosaic Virus", "is_healthy": False, "display_name": "Tomato - Tomato Mosaic Virus"},
    {"plant": "Tomato", "condition": "Healthy", "is_healthy": True, "display_name": "Tomato (Healthy)"},
]


def _softmax(logits: np.ndarray) -> np.ndarray:
    shifted = logits - np.max(logits)
    exp_vals = np.exp(shifted)
    return exp_vals / (np.sum(exp_vals) + 1e-9)


class PlantDiseasePredictor:
    """Loads the trained offline model from `models/plant_disease_model.npz`."""

    def __init__(self) -> None:
        self.classes = PLANT_CLASSES
        if not Config.MODEL_PATH.exists():
            raise FileNotFoundError(
                f"Trained model not found at {Config.MODEL_PATH}. Run `python -m src.train_model` first."
            )

        with np.load(Config.MODEL_PATH, allow_pickle=False) as data:
            self.weights = {k: data[k] for k in data.files}
        self.test_accuracy_pct = float(self.weights["test_accuracy_pct"][0]) if "test_accuracy_pct" in self.weights else None

    def get_model_summary(self) -> dict[str, Any]:
        return {
            "model_name": "PlantGuard Neural Classifier (Offline)",
            "test_accuracy_pct": self.test_accuracy_pct,
        }

    def predict(self, image_source: np.ndarray | Path | bytes) -> dict[str, Any]:
        rgb = image_source if isinstance(image_source, np.ndarray) else load_image_rgb(image_source)
        features = extract_leaf_features(rgb)[np.newaxis, :]
        x_norm = (features - self.weights["mean"]) / self.weights["std"]

        a1 = np.maximum(0.0, x_norm @ self.weights["W1"] + self.weights["b1"])
        a2 = np.maximum(0.0, a1 @ self.weights["W2"] + self.weights["b2"])
        logits = (a2 @ self.weights["W3"] + self.weights["b3"])[0]
        probs = _softmax(logits.astype(np.float64))

        top_indices = np.argsort(probs)[::-1][:3]
        best_idx = int(top_indices[0])
        best_meta = self.classes[best_idx]

        confidence_pct = round(float(probs[best_idx]) * 100.0, 2)
        unhealthy_prob = sum(
            float(probs[i]) for i, cls in enumerate(self.classes) if not cls["is_healthy"]
        )
        unhealthy_pct = round(unhealthy_prob * 100.0, 2)
        healthy_pct = round(100.0 - unhealthy_pct, 2)

        is_healthy = bool(best_meta["is_healthy"])
        plant = best_meta["plant"]
        condition = best_meta["condition"]

        if is_healthy:
            headline = f"Healthy Leaf — The {plant} plant leaf is healthy"
            status_label = "Healthy"
        else:
            headline = f"Not Healthy — {plant} plant has {condition}"
            status_label = "Not Healthy"

        top_predictions = [
            {
                "display_name": self.classes[int(i)]["display_name"],
                "plant": self.classes[int(i)]["plant"],
                "condition": self.classes[int(i)]["condition"],
                "is_healthy": bool(self.classes[int(i)]["is_healthy"]),
                "probability_pct": round(float(probs[int(i)]) * 100.0, 2),
            }
            for i in top_indices
        ]

        return {
            "headline": headline,
            "status_label": status_label,
            "is_healthy": is_healthy,
            "plant": plant,
            "condition": condition,
            "display_name": best_meta["display_name"],
            "confidence_pct": confidence_pct,
            "unhealthy_pct": unhealthy_pct,
            "healthy_pct": healthy_pct,
            "top_predictions": top_predictions,
        }
