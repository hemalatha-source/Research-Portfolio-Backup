import argparse
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
BASE = Path(__file__).resolve().parent
plt.rcParams.update({"figure.dpi": 140, "axes.spines.top": False, "axes.spines.right": False, "font.size": 10})
def cli():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--data", type=Path, default=BASE / "data")
    p.add_argument("--out", type=Path, default=BASE / "results")
    a = p.parse_args(); a.out.mkdir(parents=True, exist_ok=True); return a

def load(path):
    d=pd.read_csv(path).set_index("point").sort_index()
    if not d.index.is_unique or len(d)<3 or not np.isfinite(d[["x","y","z"]].to_numpy()).all(): raise ValueError("Need unique IDs and finite coordinates")
    return d

def align(m,r):
    mc=m-m.mean(0); rc=r-r.mean(0)
    u,_,vt=np.linalg.svd(mc.T@rc); correction=np.eye(3); correction[-1,-1]=np.linalg.det(u@vt)
    return mc@u@correction@vt+r.mean(0)

def main():
    a=cli(); ref=load(a.data/"reference.csv"); r=ref[["x","y","z"]].to_numpy(); rows=[]
    fig,ax=plt.subplots(subplot_kw={"projection":"3d"},figsize=(7,5)); ax.plot(*r.T,label="Reference",lw=3,color="#355c7d")
    for f in sorted(a.data.glob("model_*.csv")):
        d=load(f)
        if not d.index.equals(ref.index): raise ValueError("Point IDs must match")
        m=align(d[["x","y","z"]].to_numpy(),r); disp=np.linalg.norm(m-r,axis=1)
        rows.append({"model":f.stem,"aligned_rmsd_angstrom":np.sqrt(np.mean(disp**2))})
        pd.DataFrame({"point":ref.index,"displacement_angstrom":disp}).to_csv(a.out/f"{f.stem}_displacement.csv",index=False)
        ax.plot(*m.T,label=f.stem,alpha=.8,lw=1.7)
    if not rows: raise ValueError("No model files")
    pd.DataFrame(rows).to_csv(a.out/"summary.csv",index=False); ax.set(xlabel="X (Å)",ylabel="Y (Å)",zlabel="Z (Å)",title="Synthetic coordinate alignment"); ax.legend(); fig.tight_layout(); fig.savefig(a.out/"preview.png"); plt.close(fig)
if __name__=="__main__": main()
