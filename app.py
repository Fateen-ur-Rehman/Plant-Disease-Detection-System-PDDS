"""Flask web application for PlantGuard — Offline Plant Leaf Disease Detection."""

from __future__ import annotations

import base64
import io

from flask import Flask, jsonify, render_template, request
from PIL import Image
from werkzeug.exceptions import RequestEntityTooLarge

from src.config import Config
from src.image_utils import load_image_rgb
from src.plant_guide import get_plant_guide
from src.predictor import PlantDiseasePredictor

app = Flask(
    __name__,
    template_folder="templates",
    static_folder="templates",
    static_url_path="/static",
)
app.config["SECRET_KEY"] = Config.SECRET_KEY
app.config["MAX_CONTENT_LENGTH"] = Config.MAX_CONTENT_LENGTH

_predictor: PlantDiseasePredictor | None = None


def get_predictor() -> PlantDiseasePredictor:
    global _predictor
    if _predictor is None:
        _predictor = PlantDiseasePredictor()
    return _predictor


def _rgb_to_preview_data_url(rgb_img) -> str:
    """Convert any uploaded/decoded image into a browser-safe PNG data URL for preview."""
    pil_img = Image.fromarray(rgb_img)
    pil_img.thumbnail((640, 640))
    buf = io.BytesIO()
    pil_img.save(buf, format="PNG")
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/png;base64,{b64}"


@app.errorhandler(RequestEntityTooLarge)
def upload_too_large(_exc):
    return jsonify({"error": "Image exceeds the configured upload limit."}), 413


@app.route("/", methods=["GET"])
def index():
    try:
        model_info = get_predictor().get_model_summary()
        model_error = None
    except Exception as exc:
        model_info = None
        app.logger.exception("Model unavailable")
        model_error = "Load or train the model before predicting."

    return render_template(
        "index.html",
        model_info=model_info,
        model_error=model_error,
    )


@app.route("/api/predict", methods=["POST"])
def api_predict():
    if "image" not in request.files:
        return jsonify({"error": "No image file provided."}), 400

    file = request.files["image"]
    if not file or not file.filename:
        return jsonify({"error": "Please select an image file."}), 400

    raw_bytes = file.read()

    try:
        rgb_img = load_image_rgb(raw_bytes)
        prediction = get_predictor().predict(rgb_img)
        advice = get_plant_guide(
            plant=prediction["plant"],
            condition=prediction["condition"],
            is_healthy=prediction["is_healthy"],
            confidence_pct=prediction["confidence_pct"],
        )
        return jsonify(
            {
                "filename": file.filename,
                "preview_url": _rgb_to_preview_data_url(rgb_img),
                "prediction": prediction,
                "advice": advice,
            }
        )
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400
    except Exception as exc:
        app.logger.exception("Prediction failed")
        return jsonify({"error": "Prediction failed. Check the server logs."}), 500


if __name__ == "__main__":
    app.run(host=Config.HOST, port=Config.PORT, debug=Config.DEBUG)
