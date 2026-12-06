"""Regenerate supplementary ViT-Tiny diagnostics from audited CSV inputs.
Run: python plot_exp16_supplement.py
Requires NumPy, pandas, Matplotlib. No training, GPU, or downloads.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
ROOT=Path(__file__).resolve().parent
D=ROOT/"figure_data"
S=ROOT/"supp_figures"
S.mkdir(exist_ok=True)
plt.rcParams.update({
    "font.family":"DejaVu Sans","font.size":9.5,"axes.labelsize":9.5,
    "axes.titlesize":10,"xtick.labelsize":9,"ytick.labelsize":9,"legend.fontsize":8.5,
    "axes.linewidth":.8,"axes.edgecolor":"#282828","text.color":"#202020",
    "axes.labelcolor":"#202020","xtick.color":"#202020","ytick.color":"#202020",
    "axes.spines.top":False,"axes.spines.right":False,"pdf.fonttype":42,
    "savefig.facecolor":"white","figure.facecolor":"white",
    "xtick.direction":"out","ytick.direction":"out"
})
def grid(ax,axis="y"):
    ax.grid(axis=axis,color="#D6DCE1",linewidth=.55,alpha=.85)
    ax.set_axisbelow(True)
def save(fig,name):
    fig.savefig(S/name,bbox_inches="tight",pad_inches=.06)
    plt.close(fig)
h=pd.read_csv(D/"exp16_training_history.csv")
h=h[h.condition=="dense"]
fig,axs=plt.subplots(1,2,figsize=(7.2,2.65),layout="constrained")
for ax,fields,title,ylabel in [
    (axs[0],["train_clean_accuracy","val_clean_accuracy"],"(a) Accuracy","Accuracy (%)"),
    (axs[1],["train_loss","val_loss"],"(b) Cross-entropy loss","Loss")]:
    for field,c,ls,label in zip(fields,["#175A9C","#A65300"],["-","--"],["Training","Validation"]):
        g=h.groupby("epoch")[field].agg(["mean","std"])
        ax.plot(g.index,g["mean"],color=c,ls=ls,lw=1.6,label=label)
        ax.fill_between(g.index,(g["mean"]-g["std"]).clip(lower=0),(g["mean"]+g["std"]),color=c,alpha=.15,linewidth=0)
    ax.set_title(title,loc="left")
    ax.set_xlabel("Dense training epoch");ax.set_ylabel(ylabel)
    ax.set_xlim(1,300);grid(ax)
axs[0].set_ylim(0,105);axs[0].legend(frameon=False,loc="lower right")
axs[1].set_ylim(bottom=0)
save(fig,"FigS13_vit_training.pdf")
m=pd.read_csv(D/"exp16_module_sparsity.csv")
r=pd.read_csv(D/"exp16_class_recall_change.csv").sort_values("mean_recall_change_pp")
order=["Attention QKV","Attention output","Patch embedding","MLP","Classification head"]
g=m.groupby("module").sparsity_pct.agg(["mean","std"]).loc[order]
fig,axs=plt.subplots(1,2,figsize=(7.2,2.9),layout="constrained",gridspec_kw={"width_ratios":[1.05,1]})
a,b=axs
y=np.arange(len(order))
a.barh(y,g["mean"],xerr=g["std"],color=["#175A9C"]*2+["#00765D"]*3,
       height=.54,capsize=2,error_kw={"linewidth":1.1,"ecolor":"#282828"})
a.axvline(90,ls="--",lw=1,color="#444444")
a.set_yticks(y,order);a.invert_yaxis();a.set_xlim(0,105);a.set_xlabel("Masked weights (%)")
a.set_title("(a) Module sparsity",loc="left");grid(a,"x")
for yy,v in zip(y,g["mean"]):
    a.text(v-1.8,yy,f"{v:.1f}",ha="right",va="center",color="white",fontsize=8.3)
values=r.mean_recall_change_pp.to_numpy()
b.scatter(np.arange(1,101),values,s=12,c=np.where(values<0,"#A65300","#00765D"),linewidths=0)
b.axhline(0,color="#444444",lw=.9,ls="--");b.axhline(-10,color="#175A9C",lw=.8,ls=":")
b.set_xlabel("Class rank (sorted by change)");b.set_ylabel("Recall change (pp)")
b.set_title("(b) Class-wise recovery",loc="left");b.set_xlim(0,101);grid(b)
save(fig,"FigS14_vit_sparsity_recall.pdf")
