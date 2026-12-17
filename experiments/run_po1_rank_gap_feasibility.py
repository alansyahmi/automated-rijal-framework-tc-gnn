"""Exploratory rank spacing, never modifies core data or accesses test outcomes."""
import argparse
import csv
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.special import logsumexp
from scipy.spatial.distance import jensenshannon

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / "data/2_interim/rijal_fyp_modelling_pipeline/layered_scores_v3_2026-11-21/LAYERED_SCORES_WIDE_V3.csv"
STATUSES = {"observed_dissent", "observed_agreement", "observed_qualification", "observed_maqbul_to_r7"}

def load(path):
    tables = {s: np.zeros((12, 12), dtype=int) for s in ("train", "val")}
    seen = set()
    with path.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            if row["split"] not in tables:
                continue
            if row["entry_id"] in seen:
                raise ValueError("duplicate entry")
            seen.add(row["entry_id"])
            if row["status_E2"] not in STATUSES or not row["rank_B"] or not row["rank_E2"]:
                continue
            i, j = int(row["rank_B"]), int(row["rank_E2"])
            assert 1 <= i <= 12 and 1 <= j <= 12
            tables[row["split"]][i-1, j-1] += 1
    return tables["train"], tables["val"]

def fit(C, fixed=None, lam=1., seed=42, starts=3):
    # Response: Taqrib rank; predictor: categorical Tahrir rank.
    # log odds relative to response rank 1: alpha_k + phi_k beta_j.
    # Monotonic phi in [0,1]; ridge on intercepts and slopes.
    rng = np.random.default_rng(seed)
    def calc(z):
        a = np.r_[0,z[:11]]
        b = np.r_[0,z[11:22]]
        if fixed is None:
            g = np.r_[z[22:],0.]
            w = np.exp(g-logsumexp(g))
            phi = np.r_[0,np.cumsum(w)]
        else:
            phi = fixed
        eta = a[:,None]+phi[:,None]*b[None,:]
        lp = eta-logsumexp(eta,axis=0)
        D = np.exp(lp)*C.sum(0)-C
        loss = -(C*lp).sum()+lam/2*(z[:22]@z[:22])
        grad = np.r_[D.sum(1)[1:],(phi@D)[1:]]+lam*z[:22]
        if fixed is None:
            h = D@b
            dw = np.cumsum(h[:0:-1])[::-1]
            dg = w*(dw-w@dw)
            grad = np.r_[grad,dg[:-1]]
        return loss,grad,phi,lp
    best = None
    for i in range(starts):
        z = np.zeros(22+(10 if fixed is None else 0))
        if i:
            z += rng.normal(0,.2,z.shape)
        r = minimize(lambda z:calc(z)[:2],z,jac=True,method="L-BFGS-B",
                     bounds=[(None,None)]*22+([(-15,15)]*10 if fixed is None else []),
                     options={"maxiter":2000,"ftol":1e-11,"gtol":1e-6})
        if best is None or r.fun < best.fun:
            best = r
    _,_,phi,lp = calc(best.x)
    return phi,lp,best.success

def js(C):
    return np.array([jensenshannon(a,b,base=2)**2 if a.sum() and b.sum() else np.nan
                     for a,b in zip(C[:-1],C[1:])])

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT)
    args = parser.parse_args()
    T,V = load(args.input)
    print("N",T.sum(),V.sum(),"ranks",T.sum(1),V.sum(1))
    for lam in [.1,1,10]:
        for name,f in [("OSM",None),("linear",np.linspace(0,1,12)),
                       ("hukm",1-np.array([100,95,85,70,45,40,35,30,27,15,5,0])/100)]:
            s,p,ok = fit(T,f,lam)
            print(lam,name,ok,np.round(100*(1-s),2),"validation NLL",round(-(V*p).sum()/V.sum(),4))
    print("JSD train",np.round(js(T),4),"val",np.round(js(V),4))
    rng = np.random.default_rng(42)
    boot = np.array([js(np.array([rng.multinomial(r.sum(),r/r.sum()) if r.sum() else r
                                  for r in T])) for _ in range(2000)])
    print("JSD CI",np.round(np.quantile(boot,[.025,.975],axis=0),4))

if __name__ == "__main__":
    main()
