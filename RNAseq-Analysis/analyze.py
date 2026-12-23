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
    a=cli(); c=pd.read_csv(a.data/"counts.csv",index_col=0); m=pd.read_csv(a.data/"metadata.csv").set_index("sample"); v=c.to_numpy(dtype=float)
    if not c.index.is_unique or not c.columns.is_unique or not m.index.is_unique or set(c.columns)!=set(m.index) or not np.isfinite(v).all() or (v<0).any() or (v%1!=0).any(): raise ValueError("Invalid count matrix or metadata")
    m=m.loc[c.columns]; lib=c.sum();
    if (lib<=0).any() or set(m.group)!={"A","B"} or min(m.group.value_counts())<2: raise ValueError("Need positive libraries and at least two samples in each group A/B")
    log=np.log2(c.div(lib,axis=1)*1e6+1); x=log.T.to_numpy(); x-=x.mean(axis=0); u,s,_=np.linalg.svd(x,full_matrices=False); coords=u[:,:2]*s[:2]; var=s**2/(s**2).sum() if (s**2).sum()>0 else np.zeros_like(s)
    pd.DataFrame({"library_size":lib,"group":m.group}).to_csv(a.out/"sample_qc.csv"); pd.DataFrame(coords,index=c.columns,columns=["PC1","PC2"]).rename_axis("sample").to_csv(a.out/"pca.csv")
    contrast=log.loc[:,m.group.eq("B")].mean(axis=1)-log.loc[:,m.group.eq("A")].mean(axis=1); contrast.rename("mean_log2_cpm_difference_B_minus_A").to_csv(a.out/"exploratory_contrasts.csv")
    fig,ax=plt.subplots(figsize=(7,5));
    for group,color in [("A","#5384b0"),("B","#dc866f")]:
        idx=m.group.eq(group).to_numpy(); ax.scatter(*coords[idx].T,label=group,s=65,color=color)
    for i,sample in enumerate(c.columns): ax.annotate(sample,coords[i],xytext=(4,4),textcoords="offset points",fontsize=8)
    ax.set(xlabel=f"PC1 ({var[0]*100:.1f}%)",ylabel=f"PC2 ({var[1]*100:.1f}%)",title="Synthetic RNA-seq: sample PCA"); ax.legend(); fig.tight_layout(); fig.savefig(a.out/"preview.png"); plt.close(fig)
if __name__=="__main__": main()
