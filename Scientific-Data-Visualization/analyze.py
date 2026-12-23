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

def main():
    a=cli(); d=pd.read_csv(a.data/"observations.csv")
    if d.empty or d[["group","replicate"]].isna().any().any() or d.duplicated(["group","replicate"]).any() or not np.isfinite(d.value).all() or d.groupby("group").size().min()<2: raise ValueError("Invalid replicate data")
    s=d.groupby("group",sort=False).value.agg(["count","mean","std"]); s.to_csv(a.out/"summary.csv"); fig,ax=plt.subplots(figsize=(7,4)); rng=np.random.default_rng(42)
    for i,(g,vals) in enumerate(d.groupby("group",sort=False)):
        y=vals.value.to_numpy(); ax.scatter(i+rng.uniform(-.13,.13,len(y)),y,color="#619aab",alpha=.8); ax.errorbar(i,y.mean(),yerr=y.std(ddof=1),fmt="D",color="#263b55",capsize=5)
    ax.set(xticks=range(len(s)),xticklabels=s.index,ylabel="Illustrative response (a.u.)",title="Synthetic observations | mean ± SD"); fig.tight_layout(); fig.savefig(a.out/"preview.png"); fig.savefig(a.out/"figure.svg"); plt.close(fig)
if __name__=="__main__": main()
