"""Canonical Max-Defence dataset contract (historical V3 remains untouched)."""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from common.hashing import sha256_text_normalized

CANONICAL_DIR = ROOT / "results/max_defence_e1_audit/D"
LAYERED_WIDE = CANONICAL_DIR / "LAYERED_SCORES_WIDE_V3.csv"
RANK_SCALE = "linear_v1"
E1_PRESET = "off"
EXPECTED_WIDE_SHA = "779757ad43497c2a459ad705d93e3d4db9f327b7d4b69873bd54d4f6e02f3840"

def require(condition, message):
    if not condition:
        raise ValueError(message)

def validate():
    manifest = json.loads((CANONICAL_DIR / "MANIFEST.json").read_text(encoding="utf-8"))
    require(manifest["rank_scale"] == RANK_SCALE and manifest["e1_preset"] == E1_PRESET,
            "Unexpected scoring configuration")
    require(manifest["files"][LAYERED_WIDE.name]["sha256"] == EXPECTED_WIDE_SHA,
            "Canonical dataset version changed")
    for name, info in manifest["files"].items():
        require(sha256_text_normalized(CANONICAL_DIR / name) == info["sha256"], f"Output hash mismatch: {name}")
    for name, info in manifest["inputs"].items():
        require(sha256_text_normalized(ROOT / info["path"]) == info["sha256"], f"Source hash mismatch: {name}")
    with LAYERED_WIDE.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    require(len(rows) == len({r["entry_id"] for r in rows}) == 8827, "Unexpected roster")
    pairs = {"B": 0, "E2": 0}
    fallback_ids = []
    for r in rows:
        require(not r["delta_E1"] or abs(float(r["delta_E1"])) < 1e-9, "Active E1 adjustment")
        for layer in pairs:
            rank, score = r["rank_"+layer], r["score_"+layer]
            # Legacy builder carries baseline score for missing Tahrir evidence.
            # It is a fallback, never an observed reference or training target.
            if layer == "E2" and not rank and score and r["status_E2"] == "missing":
                require(bool(r["score_B"]) and abs(float(score)-float(r["score_B"])) < 1e-9
                        and bool(r["delta_E2"]) and abs(float(r["delta_E2"])) < 1e-9,
                        f"Invalid missing-reference fallback: {r['entry_id']}")
                fallback_ids.append(r["entry_id"])
                continue
            require(bool(rank) == bool(score), f"Unpaired rank/score: {r['entry_id']} {layer}")
            if rank:
                k = int(rank)
                require(1 <= k <= 12 and abs(float(score) - (12-k)*100/11) <= 0.001,
                        f"Nonlinear score: {r['entry_id']} {layer}")
                pairs[layer] += 1
    require(len(fallback_ids) == 5, "Unexpected missing-reference fallback count")
    return {"missing_reference_fallback_ids": fallback_ids, "canonical_path": str(LAYERED_WIDE.relative_to(ROOT)), "sha256": EXPECTED_WIDE_SHA,
            "rows": len(rows), "paired_scores": pairs, "rank_scale": RANK_SCALE, "e1_preset": E1_PRESET}

if __name__ == "__main__":
    print(json.dumps(validate(), indent=2))
