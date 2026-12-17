"""Compare legacy and proposed scoring without overwriting any canonical artifacts."""
import csv
import json
import sys
from pathlib import Path
from collections import Counter
import argparse

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from dataset_discovery.target_feasibility.build_layered_scores_v3 import run_build

CONFIGS = {"A": ("hukm_v1","default"), "B": ("hukm_v1","off"),
           "C": ("linear_v1","default"), "D": ("linear_v1","off")}
FIELDS = ("rank_B","rank_E2","status_B","status_E2","split",
          "taqrib_is_conditional_maqbul","suspect_alignment_reason",
          "score_B","score_E1","score_E2","delta_E1","delta_E2")
CRITICAL = FIELDS[:7]

def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    by_id = {r["entry_id"]:r for r in rows}
    assert len(rows) == len(by_id) == 8827
    return by_id

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out-dir",type=Path,default=ROOT/"results/max_defence_e1_audit")
    args = p.parse_args()
    out = args.out_dir.resolve()
    # Never overwrite an existing run or canonical dataset.
    out.mkdir(parents=True,exist_ok=False)
    tables = {}
    for name,(scale,preset) in CONFIGS.items():
        run_build(out_dir=out/name,e1_preset=preset,rank_scale=scale)
        tables[name] = read(out/name/"LAYERED_SCORES_WIDE_V3.csv")
    baseline = read(ROOT/"data/2_interim/rijal_fyp_modelling_pipeline/layered_scores_v3_2026-11-21/LAYERED_SCORES_WIDE_V3.csv")
    pairs = [("frozen","A",baseline,tables["A"])]
    pairs += [(a,b,tables[a],tables[b]) for a,b in (("A","B"),("A","C"),("B","D"),("C","D"),("A","D"))]
    summary = {}
    for a,b,x,y in pairs:
        assert x.keys() == y.keys()
        counts = Counter()
        splits = Counter()
        with (out/f"{a}_vs_{b}_changes.csv").open("w",newline="",encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["entry_id","split","field","before","after"])
            for eid in sorted(x):
                for field in FIELDS:
                    if x[eid][field] != y[eid][field]:
                        counts[field] += 1
                        splits[(x[eid]["split"],field)] += 1
                        writer.writerow([eid,x[eid]["split"],field,x[eid][field],y[eid][field]])
        summary[f"{a}_vs_{b}"] = {"changed":dict(counts),
            "by_split":{f"{s}:{k}":v for (s,k),v in splits.items()},
            "rank_status_split_gate":not any(counts[k] for k in CRITICAL)}
    summary["D_nonzero_e1"] = sum(float(r["delta_E1"] or 0)!=0 for r in tables["D"].values())
    summary["warning"] = "Passing rank/status checks is necessary but not sufficient: separately verify actual ESA/GNN features, target arrays, provenance, and metric definitions. This audit does not evaluate model performance."
    (out/"audit.json").write_text(json.dumps(summary,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(summary,indent=2))

if __name__ == "__main__":
    main()
