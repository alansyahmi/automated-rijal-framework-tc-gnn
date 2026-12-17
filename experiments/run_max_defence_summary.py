"""Consolidate Max-Defence evidence without external validation dependencies."""
from __future__ import annotations
import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from common.hashing import sha256_text_normalized
from experiments.max_defence_config import LAYERED_WIDE, EXPECTED_WIDE_SHA, validate

BASE = ROOT / "results/max_defence"

def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def checked_stage(directory, filenames):
    manifest_path = directory / "MANIFEST.json"
    m = json.loads(manifest_path.read_text(encoding="utf-8"))
    if m.get("research_configuration") != "max-defence":
        raise ValueError(f"Not a Max-Defence run: {directory}")
    if m["inputs"]["LAYERED_SCORES_WIDE_V3.csv"]["sha256"] != EXPECTED_WIDE_SHA:
        raise ValueError(f"Dataset mismatch: {directory}")
    for name in filenames:
        if sha256_text_normalized(directory / name) != m["files"][name]["sha256"]:
            raise ValueError(f"Output checksum mismatch: {name}")
    return m

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--dataset-only", action="store_true")
    p.add_argument("--stage2-dir", type=Path, default=BASE / "stage2")
    p.add_argument("--stage3-dir", type=Path, default=BASE / "stage3")
    p.add_argument("--out", type=Path, default=BASE / "CORE_SUMMARY.json")
    args = p.parse_args()
    integrity = validate()
    rows = read_csv(LAYERED_WIDE)
    shifts = Counter()
    for r in rows:
        if r["status_E2"] in {"missing", "suspect_alignment", "abstained"}:
            continue
        if r["rank_B"] and r["rank_E2"]:
            b, t = int(r["rank_B"]), int(r["rank_E2"])
            shifts["upgrade" if t < b else "downgrade" if t > b else "unchanged"] += 1
    result = {
        "configuration": "max-defence",
        "scope": "Taqrib and Tahrir; no external validation claim",
        "po1": {"integrity": integrity, "reference_status_counts": dict(Counter(r["status_E2"] for r in rows)),
                "paired_rank_shifts_all_splits": dict(shifts),
                "interpretation": "Normalized ordinal index, not a probability or independently calibrated reliability measure."},
        "po2": None, "po3": None,
        "evaluation_note": "Previously inspected test split; results are not a new independent holdout."
    }
    if not args.dataset_only:
        s2 = "STAGE2_MODEL_COMPARISON_V3.csv"
        fg = "STAGE2_ABSTAINED_FIRST_GRADE_SLICE_V3.csv"
        oof = "STAGE2_OOF_ESA_FEATURES_8827_V3.csv"
        s3 = "STAGE3_MODEL_COMPARISON_5SEED_V3.csv"
        sig = "STAGE3_SUBGROUP_AND_SIGNIFICANCE_V3.csv"
        m2 = checked_stage(args.stage2_dir, [s2, fg, oof])
        m3 = checked_stage(args.stage3_dir, [s3, sig])
        if m3["inputs"][oof]["sha256"] != m2["files"][oof]["sha256"]:
            raise ValueError("Stage 3 did not consume the selected Stage 2 OOF features")
        result["po2"] = {"test": [r for r in read_csv(args.stage2_dir / s2) if r["split"] == "test"],
                         "first_grade": read_csv(args.stage2_dir / fg)}
        result["po3"] = {"test": [r for r in read_csv(args.stage3_dir / s3) if r["split"] == "test"],
                         "significance": read_csv(args.stage3_dir / sig)}
        result["stage_manifest_hashes"] = {str(d): sha256_text_normalized(d / "MANIFEST.json")
                                           for d in (args.stage2_dir, args.stage3_dir)}
    if args.dataset_only:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with args.out.open("x", encoding="utf-8") as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
            f.write("\n")
        print(args.out)

if __name__ == "__main__":
    main()
