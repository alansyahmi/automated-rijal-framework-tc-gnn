"""Exploratory adjacent Taqrib rank distances in Tahrir outcomes."""
import argparse
import numpy as np
from run_po1_rank_gap_feasibility import DEFAULT, load, js

def wasserstein(C):
    if np.any(C.sum(axis=1) == 0):
        raise ValueError("Every rank needs observations")
    p = C / C.sum(axis=1, keepdims=True)
    return np.abs(np.diff(np.cumsum(p, axis=1)[:, :-1], axis=0)).sum(axis=1)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", type=type(DEFAULT), default=DEFAULT)
    args = p.parse_args()
    T, V = load(args.input)
    rng = np.random.default_rng(42)
    samples = np.array([rng.multinomial(int(r.sum()), r/r.sum(), size=2000)
                        for r in T]).transpose(1,0,2)
    boot = np.array([wasserstein(b) for b in samples])
    lo, hi = np.quantile(boot,[.025,.975],axis=0)
    w = wasserstein(T)
    print("Training / validation N:", T.sum(), V.sum())
    print("rank_pair,train_w1,val_w1,bootstrap_lo,bootstrap_hi,train_jsd,val_jsd")
    for i, vals in enumerate(zip(w,wasserstein(V),lo,hi,js(T),js(V)),1):
        print(f"{i}-{i+1},"+",".join(f"{x:.4f}" for x in vals))
    print("Exploratory cumulative-distance index:",np.round(100*(1-np.r_[0,np.cumsum(w)]/w.sum()),2))
    print("Recommended primary index:",np.round(np.linspace(100,0,12),2))
    print("Distances assume unit rank steps; they do not calibrate historical reliability.")

if __name__ == "__main__":
    main()
