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

def read_xvg(path):
    rows=[]
    for line in path.read_text().splitlines():
        s=line.strip()
        if not s or s.startswith(("#","@")): continue
        if s=="&": raise ValueError("Only one XVG series is supported")
        vals=s.split()
        if len(vals)!=2: raise ValueError("Expected two columns")
        rows.append([float(v) for v in vals])
    d=np.asarray(rows)
    if d.ndim!=2 or len(d)<2 or not np.isfinite(d).all() or np.any(np.diff(d[:,0])<=0): raise ValueError("Invalid series")
    return d

def main():
    a=cli(); fig,axes=plt.subplots(3,1,figsize=(8,8)); rows=[]
    for ax,(name,label,xlabel) in zip(axes,[("rmsd","RMSD (nm)","Time (ns)"),("rmsf","RMSF (nm)","Point index"),("gyration","Radius of gyration (nm)","Time (ns)")]):
        d=read_xvg(a.data/f"{name}.xvg"); y=d[:,1]; ax.plot(d[:,0],y,color="#467d8d"); ax.set(xlabel=xlabel,ylabel=label); rows.append(dict(metric=name,n=len(y),mean=y.mean(),sd=y.std(ddof=1),minimum=y.min(),maximum=y.max()))
    fig.suptitle("Synthetic MD output series (example only)"); fig.tight_layout(); fig.savefig(a.out/"preview.png"); plt.close(fig); pd.DataFrame(rows).to_csv(a.out/"summary.csv",index=False)
if __name__=="__main__": main()
