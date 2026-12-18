# PlantGuard — Plant Disease Detection System (PDDS)

A CPU-friendly, offline computer-vision research project for identifying healthy and diseased bell pepper, potato and tomato leaves. PlantGuard combines handcrafted visual features with a small NumPy neural classifier, a Flask interface, and a built-in plant-health guide.

## What it does

- Accepts common leaf-image formats (JPEG, PNG, WebP, BMP, TIFF and GIF; animated uploads use the first frame).
- Shows the predicted class, model confidence, healthy/not-healthy score breakdown and top three classes.
- Provides offline educational information about symptoms, treatment and prevention.
- Runs locally without cloud APIs, subscriptions, or a GPU once dependencies and a trained model are present.


## Application Screenshots

### Main Dashboard
An intuitive interface for offline plant leaf disease detection.

![Main Dashboard](screenshots/dashboard.png)

### Drag-and-Drop Image Upload
Users can easily upload leaf images in multiple formats.

![Image Upload](screenshots/drag-and-drop.png)

### Leaf Image Preview
Preview the selected leaf before running the AI classifier.

![Leaf Preview](screenshots/leaf-preview.png)

### Healthy and Diseased Leaf Classification

| Healthy Bell Pepper | Bell Pepper Bacterial Spot |
|---|---|
| ![Healthy Result](screenshots/healthy-result.png) | ![Disease Result](screenshots/disease-result.png) |

The system provides model confidence, classification results, symptoms, treatment guidance and preventive recommendations.

The illustrated sample images are from PlantVillage. See [ASSET_RIGHTS.md](ASSET_RIGHTS.md) for attribution.


**Research prototype, not a validated diagnostic service.** It only recognizes 15 known classes and can give confident but incorrect results for other crops, non-leaf images or unfamiliar field conditions. Scores are not calibrated probabilities. Consult local agricultural expertise before taking treatment decisions.

## Quick start (Windows PowerShell)

Install Python 3.11 or 3.12 and open this folder in VS Code.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe app.py
```

If you installed Python 3.12, replace `py -3.11` with `py -3.12`. Open http://127.0.0.1:5000 and upload a leaf photograph you have permission to use, or try the original samples/healthy and samples/unhealthy images in the private preparation ZIP. The default upload limit is 16 MB and images over 25 megapixels are rejected. Use the development server locally, not on the public internet.

The private preparation ZIP contains the existing trained model at `models/plant_disease_model.npz`. A public clone will not include that file unless maintainers verify redistribution rights and deliberately add it. If absent, train a model as described below.

Optional settings: copy `.env.example` to `.env` and adjust local settings. No API key is required. The app generates an ephemeral secret if none is set.

## Public release assets

This complete local ZIP includes the existing trained models. To let GitHub users download and run them directly, the maintainers must verify and document redistribution permissions and enable their asset group with the helper in [ASSET_RIGHTS.md](ASSET_RIGHTS.md). The ZIP itself needs no retraining. Until that check, Git deliberately ignores unverified model binaries.

## Architecture

```text
Leaf photograph → RGB decoding → 128×128 resize
 → 249 visual features → standardization
 → MLP (249 → 256 → 128 → 15) → softmax scores
 → Flask JSON API → browser report and offline guide
```

Python, Flask, NumPy, OpenCV, Pillow and locally bundled Anime.js 3.2.2.

| Crop | Supported classes |
|---|---|
| Bell pepper | Bacterial spot, healthy |
| Potato | Early blight, late blight, healthy |
| Tomato | Bacterial spot, early blight, late blight, leaf mold, Septoria leaf spot, two-spotted spider mites, target spot, yellow leaf curl virus, mosaic virus, healthy |

## Data and model

The submitted training archive has 20,638 image files (16,504 training; 2,058 validation; 2,076 test). The saved model reports 97.47% validation and 97.06% test accuracy on the original dataset split. During release preparation, the saved weights reproduced the test result (2,015/2,076; 97.06%) on the supplied test split. An exact-byte hash audit found 4 unique image hashes shared between training and test and 2 between training and validation, so these are not clean independent estimates of generalization. No field performance or adoption is established. See [MODEL_CARD.md](MODEL_CARD.md), [DATASET.md](DATASET.md) and [TEST_REPORT.md](TEST_REPORT.md).

The private preparation ZIP includes the original 54 sample images under samples/healthy and samples/unhealthy for local testing. Git ignores these images until redistribution rights are verified. The full training dataset is not included. For retraining, obtain an authorized copy and arrange the exact folders described in DATASET.md. From the repository root run:

```powershell
.\.venv\Scripts\python.exe -m src.train_model
```

The trainer writes to `models/plant_disease_model.npz`; back up existing weights before retraining.

## Project layout

```text
app.py                  Flask app and prediction API
src/config.py           Local environment and paths
src/image_utils.py      Decoding and feature extraction
src/predictor.py        Model loading and inference
src/train_model.py      CPU training
src/plant_guide.py      Educational disease information
templates/              Browser UI and local animation library
models/                 Local weights (ignored by default)
tests/                  Functional and model smoke tests
.github/workflows/      Automated tests on push and pull request
```

## API

`GET /` serves the browser UI. `POST /api/predict` accepts multipart form data with field `image` and returns prediction, advice and a preview. Example with an authorized local image:

```powershell
curl.exe -F "image=@leaf.jpg" http://127.0.0.1:5000/api/predict
```

## Contributing and licensing

See [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). The MIT license is proposed for original project code; all copyright holders must approve it before publishing. The file LICENSE-MIT-DRAFT.txt is a template, not a license grant. The original dataset, trained model, sample photographs and third-party components have separate rights considerations.

## Acknowledgments

PlantVillage dataset: Mohanty, Hughes and Salathé (2016), *Using Deep Learning for Image-Based Plant Disease Detection*, [DOI:10.3389/fpls.2016.01419](https://doi.org/10.3389/fpls.2016.01419). See also the [upstream dataset](https://github.com/spMohanty/PlantVillage-Dataset).

Anime.js by Julian Garnier. No claim is made about project users, downloads or external contributors.
