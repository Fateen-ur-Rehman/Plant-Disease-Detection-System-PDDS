"""Opt in to tracking specific local assets only after verifying redistribution rights."""
from pathlib import Path
import argparse

ROOT = Path(__file__).resolve().parent
GROUPS = (
    {
        "models": ["!/models/plant_disease_model.npz"],
        "samples": ["!/samples/", "!/samples/**"],
    }
    if (ROOT / "src" / "plant_guide.py").exists()
    else {
        "models": [
            "!/models/eye_state_model.keras", "!/models/eye_state_model.tflite",
            "!/models/drowsiness_model.keras", "!/models/drowsiness_model.tflite",
            "!/models/yawning_model.keras", "!/models/yawning_model.tflite",
        ],
        "landmarker": ["!/models/face_landmarker.task"],
    }
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("groups", nargs="+", choices=sorted(GROUPS))
    parser.add_argument("--rights-reviewed", action="store_true", help="Confirm the chosen groups have verified public redistribution rights and you have documented those rights.")
    args = parser.parse_args()
    if not args.rights_reviewed:
        parser.error("Read ASSET_RIGHTS.md and document permissions before using --rights-reviewed.")
    ignore = ROOT / ".gitignore"
    original = ignore.read_text(encoding="utf-8")
    lines = original.splitlines()
    additions = []
    # Keep blocklist defaults and explicitly allow only selected, verified assets.
    for group in args.groups:
        for rule in GROUPS[group]:
            local_path = ROOT / rule.removeprefix("!/").removesuffix("**")
            if not local_path.exists():
                parser.error(f"Expected local asset missing: {local_path.relative_to(ROOT)}")
            if rule not in lines and rule not in additions:
                additions.append(rule)
    if additions:
        ignore.write_text(original.rstrip() + "\n\n# Owner-approved asset group(s)\n" + "\n".join(additions) + "\n", encoding="utf-8")
    print("Allowed groups:", ", ".join(args.groups))
    print("Review git status and git ls-files after git add . before committing.")
    print("No files have been uploaded and no license is granted by this script.")


if __name__ == "__main__":
    main()
