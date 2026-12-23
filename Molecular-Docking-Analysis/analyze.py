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
    a=cli(); d=pd.read_csv(a.data/"scores.csv")
    if d.empty or d[["compound","pose"]].isna().any().any() or d.duplicated(["compound","pose"]).any() or not np.isfinite(d.score).all(): raise ValueError("Invalid scores table")
    s=d.groupby("compound",sort=True).score.agg(["count","median","min","max"]); s.to_csv(a.out/"summary.csv")
    fig,ax=plt.subplots(figsize=(7,4)); groups=[g.score.to_numpy() for _,g in d.groupby("compound",sort=True)]; ax.boxplot(groups,tick_labels=s.index,patch_artist=True,boxprops={"facecolor":"#bcded9"}); ax.set(ylabel="Illustrative score (arbitrary units)",title="Synthetic docking-style scores"); fig.tight_layout(); fig.savefig(a.out/"preview.png"); plt.close(fig)
if __name__=="__main__": main()
