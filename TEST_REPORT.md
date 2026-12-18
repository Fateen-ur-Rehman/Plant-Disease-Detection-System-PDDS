# Release preparation test report

Executed on Linux, Python 3.12.16, Flask 3.1.3, NumPy 2.3.5, OpenCV 4.14.0, Pillow 12.3.0.

| Check | Result |
|---|---|
| unittest smoke suite | 7 passed, including local original-weight inference |
| Python compile check | Passed |
| JavaScript syntax check (Node) | Passed |
| Flask prediction requests using supplied sample photos | 54/54 returned HTTP 200 |
| Healthy/unhealthy match against supplied sample folder labels | 16/16 healthy, 38/38 unhealthy |
| Original held-out test split, original saved weights | 2,015/2,076 correct (97.0617%) |
| Exact-byte hash overlap across train/val | 2 unique image hashes |
| Exact-byte hash overlap across train/test | 4 unique image hashes |
| Exact-byte hash overlap across val/test | 0 unique image hashes |

Test-split score computed with OpenCV color decoding, original feature extraction, saved normalization stats, existing MLP weights and sorted class labels. The sample check is only a functional smoke check, not an independent benchmark: sample provenance is unverified. Exact duplicate leakage means the supplied test score is not a clean unseen estimate. No retraining, field evaluation, near-duplicate detection, Windows execution, live browser visual QA or GitHub-hosted CI run occurred. The GitHub workflow is included and will run after a push; without the optional local weights, the model smoke test is skipped and the synthetic fixture tests still run.

The original NPZ is byte-for-byte unchanged. The dataset, .env, project PDF and caches are not included. All 54 original sample images were restored to the private ZIP, verified byte-for-byte and ignored by Git.

## Complete local release revision
7/7 automated tests passed again. All 54 samples are included unchanged. The permission-gated asset helper was verified in an isolated test directory: default Git staging excludes the weights and original samples; opting into both groups exposes only the 55 expected assets. This was a script test, not a grant of redistribution rights.
