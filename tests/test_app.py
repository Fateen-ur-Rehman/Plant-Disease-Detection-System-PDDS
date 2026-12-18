"""Functional smoke tests; synthetic fixtures are not disease-validation data."""
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
from PIL import Image

import app as web
from src.config import Config
from src.image_utils import load_image_rgb, extract_leaf_features
from src.predictor import PlantDiseasePredictor


def png():
    stream = io.BytesIO()
    Image.new("RGB", (64, 64), (80, 150, 40)).save(stream, format="PNG")
    return stream.getvalue()


class TestPlantGuard(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.model = Path(self.tmp.name) / "fixture.npz"
        # Shape-compatible artificial weights; never shipped as a trained model.
        np.savez(self.model, mean=np.zeros((1,249)), std=np.ones((1,249)),
                 W1=np.zeros((249,256)), b1=np.zeros((1,256)),
                 W2=np.zeros((256,128)), b2=np.zeros((1,128)),
                 W3=np.zeros((128,15)), b3=np.zeros((1,15)))
        self.patch = patch.object(Config, "MODEL_PATH", self.model)
        self.patch.start()
        web._predictor = None
        self.client = web.app.test_client()

    def tearDown(self):
        web._predictor = None
        self.patch.stop()
        self.tmp.cleanup()

    def test_features(self):
        rgb = load_image_rgb(png())
        self.assertEqual(rgb.shape, (64,64,3))
        features = extract_leaf_features(rgb)
        self.assertEqual(features.shape, (249,))
        self.assertTrue(np.isfinite(features).all())

    def test_home_and_assets(self):
        self.assertEqual(self.client.get("/").status_code, 200)
        for asset in ("style.css", "app.js", "anime.min.js"):
            with self.client.get("/static/" + asset) as response:
                self.assertEqual(response.status_code, 200)

    def test_prediction_contract(self):
        result = self.client.post("/api/predict", data={"image": (io.BytesIO(png()), "synthetic.png")})
        self.assertEqual(result.status_code, 200, result.get_json())
        body = result.get_json()
        p = body["prediction"]
        self.assertEqual(len(p["top_predictions"]), 3)
        self.assertAlmostEqual(p["healthy_pct"] + p["unhealthy_pct"], 100, places=2)
        self.assertTrue(body["preview_url"].startswith("data:image/png;base64,"))
        self.assertIn("advice", body)

    def test_missing_upload(self):
        self.assertEqual(self.client.post("/api/predict").status_code, 400)

    def test_bad_upload(self):
        self.assertEqual(self.client.post("/api/predict", data={"image": (io.BytesIO(b"not an image"), "bad.png")}).status_code, 400)

    def test_oversized_upload(self):
        with patch.dict(web.app.config, {"MAX_CONTENT_LENGTH": 100}):
            r = self.client.post("/api/predict", data={"image": (io.BytesIO(png()), "image.png")})
            self.assertEqual(r.status_code, 413)
            self.assertIn("error", r.get_json())


class TestLocalModel(unittest.TestCase):
    @unittest.skipUnless(Config.MODEL_PATH.is_file(), "Optional trained model not distributed")
    def test_real_model_smoke(self):
        p = PlantDiseasePredictor().predict(png())
        self.assertEqual(len(p["top_predictions"]), 3)
        self.assertTrue(0 <= p["confidence_pct"] <= 100)


if __name__ == "__main__":
    unittest.main()
