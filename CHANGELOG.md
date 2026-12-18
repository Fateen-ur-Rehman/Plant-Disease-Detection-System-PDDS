# Changelog

## Unreleased — repository preparation

- Preserved the original model architecture, weights, training code and UI.
- Added dependencies, environment example, ignored private/generated assets, model and data documentation, test suite and GitHub Actions.
- Replaced an insecure default secret with an ephemeral random value, handled oversized uploads and avoided sending internal exception details to the browser.
- Removed unsupported accuracy fallback and clarified model limitations.
- Excluded the raw dataset and original PDF; restored all 54 original sample images to the private local ZIP, ignored by Git pending rights review.

- Added explicit opt-in helper for owner-approved model/sample asset tracking and an asset-permission checklist.
