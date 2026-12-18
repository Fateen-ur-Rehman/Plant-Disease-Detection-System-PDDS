# Dataset and reproducibility

The original archive contains a PlantVillage-derived 15-class dataset. Its README identifies Kaggle but does not give the exact Kaggle dataset URL, version or license. Upstream reference: https://github.com/spMohanty/PlantVillage-Dataset and https://doi.org/10.3389/fpls.2016.01419.

Do not assume that a public download grants permission to republish. Locate the exact Kaggle source and its license, record its identifier/version, and verify terms for images and trained weights. Keep images local unless authorized. The original split provenance and leaf-group independence are not documented. An exact-byte SHA-256 audit of all supplied images found 2 unique hashes shared across train/validation and 4 across train/test; none across validation/test. This does not detect near-duplicates or multiple views of the same leaf. Rebuild grouped, deduplicated splits before claiming independent performance.

The existing training script requires identical class folders under each of `dataset/train/`, `dataset/val/` and `dataset/test/`:

```text
Pepper__bell___Bacterial_spot
Pepper__bell___healthy
Potato___Early_blight
Potato___Late_blight
Potato___healthy
Tomato_Bacterial_spot
Tomato_Early_blight
Tomato_Late_blight
Tomato_Leaf_Mold
Tomato_Septoria_leaf_spot
Tomato_Spider_mites_Two_spotted_spider_mite
Tomato__Target_Spot
Tomato__Tomato_YellowLeaf__Curl_Virus
Tomato__Tomato_mosaic_virus
Tomato_healthy
```

Original archive file counts: train 16,504; validation 2,058; test 2,076. Keep related photographs of the same leaf in one split when creating a new dataset. Use validation for model selection and test only for final evaluation. Record exact splits, seed, class-level results and dataset licenses in any published experiment. The trainer uses NumPy seed 42, 45 epochs, Adam, class weighting, dropout and cosine learning-rate decay.
