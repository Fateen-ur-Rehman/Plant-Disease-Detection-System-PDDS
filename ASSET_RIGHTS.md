# Release asset permissions

The complete local ZIP contains your trained NPZ and all 54 original sample photos. They are not automatically tracked in Git because their public distribution rights remain unconfirmed.

## Confirm permissions

1. Identify the exact Kaggle dataset URL and version used for training, not just the name PlantVillage. Find its license and any linked original author terms. Upstream research: https://github.com/spMohanty/PlantVillage-Dataset and https://doi.org/10.3389/fpls.2016.01419.
2. Ask the rights holder if that dataset's terms allow public distribution of the trained model weights, including modification and use by other people. Training on downloaded data alone does not establish what can be redistributed.
3. Identify the source of every original sample photo (including format-converted copies). Confirm permission for public redistribution. If you took a photo yourself, confirm you own its rights and have not assigned them. If a photo came from a dataset, check its source license and attribution conditions.
4. Record each applicable source URL, exact license, attribution, date and permission scope here (and in MODEL_CARD.md or individual sample notices where needed). Keep evidence of written permissions privately if required. Never imply a model or image is MIT-licensed just because the source code is.
5. If all original project owners approve MIT for the source, complete LICENSE-MIT-DRAFT.txt, rename to LICENSE and update README.md. Verify any institutional obligations.

| Asset group | Current status | Evidence to complete |
|---|---|---|
| models/plant_disease_model.npz | Pending | Training-data source/version, model redistribution terms, copyright/weight license |
| samples/healthy and samples/unhealthy | Pending | Photo source and reuse permissions for all 54 originals |

Only if permissions are confirmed for the chosen group, run:
```powershell
python prepare_public_assets.py models samples --rights-reviewed
```

If only one group is confirmed, include only that group's name. This changes Git ignore rules for the selected assets, not licenses. For assets with unresolved rights, use a legally obtained alternative or leave them local. Raw dataset files and secrets should remain ignored. Do not upload the ZIP as a single Git file; commit its extracted contents.
