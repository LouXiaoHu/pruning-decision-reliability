"""Reproduce the six manuscript figures and two supplementary recall heatmaps.
Run from any directory: python plot_final_figures.py
Dependencies: numpy, pandas, matplotlib. No training or external data required.
All numeric input is in figure_data/ (see FIGURE_PROVENANCE.md).
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.ticker import MaxNLocator

ROOT = Path(__file__).resolve().parent
D = ROOT / "figure_data"
F = ROOT / "figures"
S = ROOT / "supp_figures"
F.mkdir(exist_ok=True)
S.mkdir(exist_ok=True)
bench = pd.read_csv(D/"benchmark_no_recovery.csv")
radius = pd.read_csv(D/"radius_sweep.csv")
per = pd.read_csv(D/"fixed_epoch_per_seed.csv")
cls = pd.read_csv(D/"fixed_epoch_per_class.csv")
pairs = pd.read_csv(D/"fixed_epoch_paired_differences.csv")
archs = ["ResNet-18", "MobileNetV2"]
epochs = [5,10,20]
protocols = ["full_finetune_lr1e-03","freeze_bn_stats_only_lr1e-03",
             "freeze_bn_affine_only_lr1e-03","conv_linear_only_lr1e-03"]
names = ["Full FT","Frozen BN stats","Frozen BN affine","Conv/Linear-only"]
short = ["Full FT","BN stats","BN affine","Conv/Linear"]
# High-contrast palette, plus markers/linestyles to support grayscale printing.
colors = ["#175A9C","#A65300","#703D91","#00765D"]
arch_colors = ["#175A9C","#A65300"]
markers = ["o","s","^","D"]
styles = ["-","--","-.",":"]
plt.rcParams.update({
    "font.family":"DejaVu Sans", "font.size":9.5, "axes.labelsize":9.5,
    "axes.titlesize":10, "axes.titleweight":"medium", "xtick.labelsize":9,
    "ytick.labelsize":9, "legend.fontsize":8.5, "axes.linewidth":.8,
    "axes.edgecolor":"#282828", "text.color":"#202020",
    "axes.labelcolor":"#202020","xtick.color":"#202020","ytick.color":"#202020",
    "axes.spines.top":False,"axes.spines.right":False,
    "pdf.fonttype":42,"ps.fonttype":42,"savefig.facecolor":"white",
    "figure.facecolor":"white","axes.facecolor":"white",
    "xtick.direction":"out","ytick.direction":"out","xtick.major.size":3,"ytick.major.size":3
})
def save(fig,path):
    fig.savefig(path,format="pdf",bbox_inches="tight",pad_inches=.055)
    plt.close(fig)
def panel(ax,label,title=None):
    ax.set_title(f"({label})"+(" "+title if title else ""),loc="left",pad=7)
def grid(ax,axis="y"):
    ax.grid(axis=axis,color="#D6DCE1",linewidth=.55,alpha=.85)
    ax.set_axisbelow(True)
def strategy_legend(fig, y=.995):
    handles=[Line2D([0],[0],color=c,marker=m,ls=ls,lw=1.65,ms=4.3,label=n)
             for c,m,ls,n in zip(colors,markers,styles,names)]
    fig.legend(handles=handles,loc="upper center",bbox_to_anchor=(.5,y),ncol=2,
               frameon=False,columnspacing=1.8,handlelength=2.6,borderaxespad=0)

# Figure 1: use the complete no-recovery rows from Stage 2 Tables S1/S2.
fig,axs=plt.subplots(1,2,figsize=(6.65,2.65),sharey=True)
for i,(ax,ds) in enumerate(zip(axs,["CIFAR-10","CIFAR-100"])):
    for a,c,m,ls in zip(archs,arch_colors,["o","s"],["-","--"]):
        q=bench[(bench.dataset==ds)&(bench.arch==a)].set_index("sparsity").reindex([0,70,80,90])
        # Numeric sparsity scale, not equal-spaced categorical labels.
        ax.errorbar(q.index,q.clean_mean,yerr=q.clean_sd,label=a,color=c,marker=m,
                    ls=ls,lw=1.65,ms=4.5,capsize=2.5,elinewidth=1)
    panel(ax,"ab"[i],ds); ax.set_xlabel("Global sparsity (%)")
    ax.set_xticks([0,70,80,90]); ax.set_xlim(-3,95); ax.set_ylim(0,102)
    ax.axvspan(80,90,color="#E8EDF2",zorder=-2,alpha=.65); grid(ax)
axs[0].set_ylabel("Clean accuracy (%)")
fig.legend(*axs[0].get_legend_handles_labels(),loc="upper center",bbox_to_anchor=(.5,1.02),
           ncol=2,frameon=False)
fig.subplots_adjust(left=.10,right=.985,bottom=.18,top=.79,wspace=.19)
save(fig,F/"Fig01_pruning_degradation.pdf")

# Figure 2: 2x3. Columns have metric-specific scales; architecture rows explicitly labelled.
mcols=["model_clean_accuracy","apgd_accuracy","prediction_agreement_pct"]
titles=["Clean accuracy","APGD accuracy","Prediction agreement"]
agg=per.groupby(["arch","epoch","protocol"])[mcols].agg(["mean","std"])
fig,axs=plt.subplots(2,3,figsize=(6.7,4.85))
for r,a in enumerate(archs):
    for c,(metric,title) in enumerate(zip(mcols,titles)):
        ax=axs[r,c]
        for pr,col,m,ls in zip(protocols,colors,markers,styles):
            q=agg.loc[(a,slice(None),pr),metric].droplevel(["arch","protocol"]).reindex(epochs)
            ax.errorbar(epochs,q["mean"],yerr=q["std"],color=col,ls=ls,marker=m,
                        lw=1.45,ms=4,capsize=2,elinewidth=.85)
        panel(ax,"abcdef"[r*3+c],title if r==0 else None)
        ax.set_xticks(epochs);ax.set_xlim(3.4,21.6);grid(ax)
        ax.yaxis.set_major_locator(MaxNLocator(4))
        if r==0: ax.tick_params(labelbottom=False)
        else: ax.set_xlabel("Recovery epoch")
        if c==0: ax.set_ylabel(a+"\nAccuracy (%)")
        elif c==1: ax.set_ylabel("Accuracy (%)")
        else: ax.set_ylabel("Agreement (%)")
# Equal scales within each metric, to expose differences across architectures.
for c,lim in enumerate([(62,77.6),(0,16),(77,91)]):
    for ax in axs[:,c]: ax.set_ylim(*lim)
strategy_legend(fig)
fig.subplots_adjust(left=.13,right=.985,bottom=.11,top=.86,wspace=.48,hspace=.40)
save(fig,F/"Fig02_fixed_epoch_reliability.pdf")

# Figure 3: 2x2 paired points, grouped by epoch and architecture, with seed markers.
delta_cols=["clean_delta_pp","apgd_delta_pp","agreement_delta_pp","degraded_delta_pp"]
delta_titles=["Clean accuracy","APGD accuracy","Prediction agreement","Degraded transitions"]
fig,axs=plt.subplots(2,2,figsize=(6.7,4.55))
ys={ (a,e): i*2.45+j*.82 for i,e in enumerate(epochs) for j,a in enumerate(archs)}
ticks=[ys[a,e] for e in epochs for a in archs]
ticklabels=[f"{e} | {'R18' if a==archs[0] else 'MNV2'}" for e in epochs for a in archs]
seed_markers=["o","s","^"]
for i,(ax,metric,title) in enumerate(zip(axs.flat,delta_cols,delta_titles)):
    for j,a in enumerate(archs):
        for e in epochs:
            q=pairs[(pairs.arch==a)&(pairs.epoch==e)].sort_values("seed")
            y=ys[a,e]
            for k,(_,row) in enumerate(q.iterrows()):
                ax.scatter(row[metric],y+(k-1)*.19,marker=seed_markers[k],
                           edgecolor=arch_colors[j],facecolor="white",s=25,lw=1.05,zorder=3)
            ax.scatter(q[metric].mean(),y,marker="D",c=arch_colors[j],s=27,zorder=4)
    ax.axvline(0,color="#444444",ls="--",lw=.9,zorder=1)
    ax.set_yticks(ticks,ticklabels if i%2==0 else [""]*len(ticks))
    ax.set_ylim(max(ticks)+.55,-.55)
    ax.set_xlabel("Difference (pp)")
    panel(ax,"abcd"[i],title);grid(ax,"x")
    ax.xaxis.set_major_locator(MaxNLocator(5))
handles=[Line2D([0],[0],color=col,marker="D",ls="",label=a,ms=5) for a,col in zip(archs,arch_colors)]
handles += [Line2D([0],[0],color="#333333",marker=m,markerfacecolor="white",ls="",label=f"Seed {s}",ms=5)
            for s,m in zip([42,123,2024],seed_markers)]
handles += [Line2D([0],[0],color="#333333",marker="D",ls="",label="Mean",ms=5)]
fig.legend(handles=handles,ncol=3,frameon=False,loc="upper center",bbox_to_anchor=(.5,1.005),
           columnspacing=1.4,handletextpad=.45)
fig.subplots_adjust(left=.16,right=.98,bottom=.11,top=.82,wspace=.19,hspace=.55)
save(fig,F/"Fig03_paired_contrasts.pdf")

# Figure 4: composition at each duration; horizontal bars, uniform 0--100% scale.
trans=["stable_correct_pct","degraded_pct","recovered_pct","persistent_error_pct"]
tlabels=["Stable correct","Degraded","Recovered","Persistent error"]
tcolors=["#176A59","#A83232","#C58C35","#89949E"]
tmean=per.groupby(["arch","epoch","protocol"])[trans].mean()
fig,axs=plt.subplots(3,2,figsize=(6.7,4.8),sharex=True)
for r,e in enumerate(epochs):
    for c,a in enumerate(archs):
        ax=axs[r,c]
        q=tmean.loc[(a,e)].reindex(protocols)
        left=np.zeros(4)
        for m,cl in zip(trans,tcolors):
            vals=q[m].to_numpy()
            ax.barh(np.arange(4),vals,left=left,color=cl,height=.68,edgecolor="white",linewidth=.45)
            left+=vals
        assert np.allclose(left,100)
        ax.set_yticks(range(4),short if c==0 else [""]*4)
        ax.set_ylim(3.6,-.6);ax.set_xlim(0,100);ax.set_xticks([0,25,50,75,100]);grid(ax,"x")
        panel(ax,"abcdef"[r*2+c],a+f" | epoch {e}")
        if r==2: ax.set_xlabel("Share of test images (%)")
        else: ax.tick_params(labelbottom=False)
        if c==1: ax.tick_params(axis="y",length=0)
fig.legend(handles=[Patch(facecolor=c,label=l) for c,l in zip(tcolors,tlabels)],ncol=2,
           loc="upper center",bbox_to_anchor=(.5,1.005),frameon=False,columnspacing=2)
fig.subplots_adjust(left=.19,right=.985,bottom=.10,top=.86,wspace=.09,hspace=.58)
save(fig,F/"Fig04_correctness_transitions.pdf")

# Figure 5: 100 classes per strategy; average each class over three seeds first.
clmean=cls.groupby(["arch","epoch","protocol","class_id"],as_index=False).recall_delta_pp.mean()
fig,axs=plt.subplots(1,2,figsize=(6.7,2.7),sharex=True)
for i,(ax,a) in enumerate(zip(axs,archs)):
    distributions=[clmean[(clmean.arch==a)&(clmean.epoch==20)&(clmean.protocol==pr)].recall_delta_pp.to_numpy()
                   for pr in protocols]
    assert all(len(v)==100 for v in distributions)
    bp=ax.boxplot(distributions,positions=np.arange(4),vert=False,whis=(0,100),
                  patch_artist=True,widths=.53,showfliers=False,manage_ticks=False,
                  medianprops={"color":"#202020","linewidth":1.7})
    for k,box in enumerate(bp["boxes"]):
        box.set(facecolor=colors[k],alpha=.22,edgecolor=colors[k],linewidth=1.2)
        for line in bp["whiskers"][2*k:2*k+2]+bp["caps"][2*k:2*k+2]:
            line.set(color=colors[k],linewidth=1.2)
    ax.set_yticks(range(4),short if i==0 else [""]*4)
    ax.set_ylim(3.65,-.65);ax.set_xlim(-11,7)
    ax.axvline(0,color="#555555",ls="--",lw=.9)
    ax.set_xlabel("Recall change (pp)");panel(ax,"ab"[i],a)
    grid(ax,"x");ax.set_xticks([-10,-5,0,5])
    if i: ax.tick_params(axis="y",length=0)
fig.subplots_adjust(left=.19,right=.985,bottom=.18,top=.87,wspace=.12)
save(fig,F/"Fig05_class_recall.pdf")

# Figure 6: use the original validation-selected radius sweep, not fixed-epoch results.
q=radius[(radius.dataset=="CIFAR-100")&(radius.arch=="ResNet-18")]
fig,axs=plt.subplots(1,2,figsize=(6.65,2.65))
for pr,col,m,ls in zip(["No recovery","Full fine-tuning","Conv/Linear-only"],
                        ["#333333",colors[0],colors[3]],["x","o","D"],[":","-","--"]):
    a=q[q.protocol==pr].set_index("radius").reindex([1,2,4])
    x=np.arange(3)
    axs[0].errorbar(x,a.apgd_mean,yerr=a.apgd_sd,marker=m,color=col,ls=ls,
                    lw=1.6,ms=4.5,capsize=2.5,label="Full FT" if pr=="Full fine-tuning" else pr)
    axs[1].plot(x,100*a.apgd_mean/a.apgd_mean.iloc[0],marker=m,color=col,ls=ls,lw=1.6,ms=4.5)
for i,ax in enumerate(axs):
    ax.set_xticks(range(3),["1/255","2/255","4/255"])
    ax.set_xlabel(r"$\ell_\infty$ attack radius $\epsilon$")
    panel(ax,"ab"[i],["Absolute accuracy","Relative retention"][i]);grid(ax)
    ax.set_xlim(-.12,2.12)
axs[0].set_ylabel("APGD accuracy (%)");axs[0].set_ylim(0,14.5)
axs[1].set_ylabel("Retained accuracy (%)");axs[1].set_ylim(0,105)
fig.legend(*axs[0].get_legend_handles_labels(),ncol=3,frameon=False,loc="upper center",
           bbox_to_anchor=(.5,1.01),columnspacing=1.2)
fig.subplots_adjust(left=.12,right=.98,bottom=.20,top=.79,wspace=.36)
save(fig,F/"Fig06_radius_sensitivity.pdf")

# Supplementary S11/S12: all 12 conditions, 100 class-wise mean recall changes.
# Use one shared color range across both architectures.
limit=np.ceil(clmean.recall_delta_pp.abs().max())
for a,name in zip(archs,["FigS11_fixed_recall_resnet18.pdf","FigS12_fixed_recall_mobilenetv2.pdf"]):
    fig,ax=plt.subplots(figsize=(6.8,3.5))
    tmp=clmean[clmean.arch==a].set_index(["epoch","protocol","class_id"])
    matrix=np.stack([tmp.loc[(e,pr),"recall_delta_pp"].reindex(range(100)).to_numpy()
                     for e in epochs for pr in protocols])
    im=ax.imshow(matrix,aspect="auto",interpolation="nearest",cmap="RdBu",vmin=-limit,vmax=limit)
    ax.set_yticks(range(12),[f"{e} | {sh}" for e in epochs for sh in short],fontsize=8)
    ax.set_xticks([0,19,39,59,79,99],[0,19,39,59,79,99]);ax.set_xlabel("CIFAR-100 class ID")
    ax.set_title(a+": class-wise recall change (pp)",loc="left")
    for y in [3.5,7.5]: ax.axhline(y,color="white",lw=1.6)
    cb=fig.colorbar(im,ax=ax,shrink=.92,pad=.025);cb.set_label("Recall change (pp)")
    fig.subplots_adjust(left=.20,right=.92,bottom=.14,top=.89)
    save(fig,S/name)
