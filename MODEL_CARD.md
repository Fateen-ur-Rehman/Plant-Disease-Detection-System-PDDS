# PlantGuard model card

## Model details
Local NumPy multilayer perceptron, 249 inputs, hidden layers 256 and 128, 15 outputs. Features include color histograms, regional RGB/LAB statistics, lesion color ratios and edges/texture. The NPZ stores standardization statistics and weights; loading disables pickle. The local bundled artifact is the original uploaded model, not retrained during repository preparation.

## Intended use
Educational demonstrations and research with leaf photographs of bell pepper, potato and tomato. Not a general plant identification tool, laboratory diagnosis, pesticide prescription or autonomous agricultural decision system.

## Performance and evidence
The original NPZ metadata records validation accuracy 97.47% and test accuracy 97.06%. The original archive has 20,638 labeled image files in train/val/test splits. The saved weights reproduced the test result: 2,015 correct out of 2,076 using the original feature extraction and OpenCV decoding. A SHA-256 audit found 4 unique image hashes present in both train and test, 2 in both train and validation, and none in both validation and test. Duplicate or related images can inflate scores; the existing split is not independently clean. These metrics describe the supplied experiment, not demonstrated field accuracy. Class-level results, confidence calibration, external validation, and grouping of related leaf images are not established by the original documentation.

## Limitations
Controlled backgrounds may differ from field conditions; lighting, blur, mixed infections, cultivar, growth stage, unseen diseases and unfamiliar crops may change predictions. The model always selects a known class and has no validated out-of-distribution rejection. Softmax output is a model score, not a calibrated likelihood of disease. Expert inspection and local treatment guidance are needed.

## Rights and distribution
The exact source version and reuse terms of the training data and model are unverified. The private ZIP preserves the existing weights for local use, but Git ignores them by default. Maintainers must establish rights and document the model's own license before public redistribution.
