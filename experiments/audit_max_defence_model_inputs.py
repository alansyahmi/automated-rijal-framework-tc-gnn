"""Non-destructive compatibility audit; no model training or inference."""
import csv
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
import torch
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from experiments.run_stage2_esa_benchmarks_v3 import (
    load_v3_stage2_inputs, TASK_A_V14, build_name_stripped_text, normalize_text,
)
from experiments.run_stage3_tc_gnn_benchmarks_v3 import (
    GRAPH_EDGES, DEFAULT_STAGE2_DIR, load_graph_and_struct_features,
    build_semantic_knn_view,
)
from experiments.v3_common import build_meta_matrix, compute_metrics

def read(p):
    with p.open(encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))

def digest(x):
    if torch.is_tensor(x):
        x = x.detach().cpu().numpy()
    if isinstance(x,np.ndarray) and x.dtype.kind not in "OUS":
        return hashlib.sha256(str((x.shape,str(x.dtype))).encode()+x.tobytes()).hexdigest()
    if isinstance(x,np.ndarray):
        x=x.tolist()
    return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True).encode()).hexdigest()

def snapshot(path, edges, oof, spans):
    d=load_v3_stage2_inputs(layered_csv=path)
    rows=d["all_rows"]
    ids=[r["entry_id"] for r in rows]
    assert ids == [r["entry_id"] for r in oof]
    out={k:d[k] for k in ("statuses_e2","splits","eligible_eval","idx_train","idx_val",
        "idx_test","idx_first_grade","y_rank_all","score_b_all","y_shift_all","is_maqbul_all")}
    out["ids"]=ids
    out["full_text"]=[normalize_text(r["taqrib_text_verbatim"]) for r in rows]
    out["stripped_text"]=[build_name_stripped_text(r,spans.get(r["entry_id"],"")) for r in rows]
    meta,names=build_meta_matrix(rows)
    out["meta"]=meta
    out["meta_names"]=names
    cols=[c for c in oof[0] if c not in ("entry_id","split","in_core_cohort_7258")]
    sem=np.array([[float(r[c]) for c in cols] for r in oof],dtype=np.float32)
    out["semantic"]=sem
    out["semantic_names"]=cols
    pca=np.array([[float(r[f"arabert_cls_pca_{i:02d}"]) for i in range(32)] for r in oof],dtype=np.float32)
    knn,attr=build_semantic_knn_view(pca,k=8)
    out["knn_edges"],out["knn_attr"]=knn,attr
    tabaqa=np.array([int(r["tabaqa_1_to_12"]) if r["tabaqa_1_to_12"] else -1 for r in rows])
    idx={eid:i for i,eid in enumerate(ids)}
    def std(x):
        return StandardScaler().fit(x[d["idx_train"]]).transform(x).astype(np.float32)
    for mode in ("chrono_sanad","unpruned_sanad","chrono_consolidated"):
        g=load_graph_and_struct_features(rows,edges,idx,d["score_b_all"],tabaqa,mode)
        for k in ("struct","struct_names","edge_index_fwd","edge_attr_fwd","edge_index_rev","edge_attr_rev","edge_index_undir"):
            out[mode+":"+k]=g[k]
        out[mode+":standardized"]=std(np.hstack([meta,sem,g["struct"]]))
        if mode=="chrono_sanad":
            tab=[i for i,n in enumerate(names) if n=="tabaqa_num" or n.startswith("subtier_") or n.startswith("sigil_")]
            out["G1_standardized"]=std(np.hstack([meta[:,tab],g["struct"]]))
    return {k:digest(v) for k,v in out.items()}

def main():
    base=ROOT/"results/max_defence_e1_audit"
    edges=read(GRAPH_EDGES)
    oof=read(DEFAULT_STAGE2_DIR/"STAGE2_OOF_ESA_FEATURES_8827_V3.csv")
    spans={r["entry_id"]:r["first_complete_target_span_exact"] for r in read(TASK_A_V14)}
    a=snapshot(base/"A/LAYERED_SCORES_WIDE_V3.csv",edges,oof,spans)
    d=snapshot(base/"D/LAYERED_SCORES_WIDE_V3.csv",edges,oof,spans)
    checks={k:a[k]==d[k] for k in a}
    result={"checks":checks,"all_equal":all(checks.values()),"hashes_A":a,"hashes_D":d,
        "limitations":"Shared existing OOF features; no regeneration, tokenizer execution, checkpoint inference, or independent leakage/provenance audit. Numerical reporting must be migrated separately."}
    path=ROOT/"results/max_defence_model_compatibility.json"
    with path.open("x",encoding="utf-8") as f:
        json.dump(result,f,indent=2)
        f.write("\n")
    print(json.dumps({"checks":checks,"all_equal":result["all_equal"]},indent=2))
    if not result["all_equal"]:
        sys.exit(1)

if __name__=="__main__":
    main()
