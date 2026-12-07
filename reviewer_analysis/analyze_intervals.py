"""Compute exploratory seed-level t intervals and no-recovery decision summaries."""
from pathlib import Path
import argparse
import pandas as pd
import numpy as np
# Two-sided 95% Student t quantile with 2 degrees of freedom (three seeds).
T95 = 4.302652729696142

def summarize(frame, keys, columns):
    out=[]
    for key,g in frame.groupby(keys,sort=False):
        assert len(g)==3 and set(g.seed)=={42,123,2024}
        row=dict(zip(keys,key if isinstance(key,tuple) else (key,)))
        for c in columns:
            x=g[c].to_numpy(dtype=float)
            assert np.isfinite(x).all()
            mean=x.mean(); sd=x.std(ddof=1); half=T95*sd/np.sqrt(3)
            row.update({c+"_mean":mean,c+"_sd":sd,c+"_lo95":mean-half,c+"_hi95":mean+half})
        out.append(row)
    return pd.DataFrame(out)

def run(root,out):
    root,out=Path(root),Path(out);out.mkdir(parents=True,exist_ok=True)
    f=pd.read_csv(root/"review_analysis/bn_factorial_per_seed.csv")
    contrasts=summarize(f,["architecture","epoch","metric"],["stats_effect_pp","affine_effect_pp","interaction_pp","both_minus_ft_pp"])
    e=pd.read_csv(root/"results_compression_exp11_decision_reliability/formal/exp11_per_seed_summary.csv")
    e=e[(e.source=="exp8")&(e.protocol=="no_recovery")].copy()
    assert len(e)==6 and e.n.eq(10000).all()
    e["architecture"]=e.architecture.map({"resnet18_cifar":"ResNet-18","mobilenetv2_cifar_stride1":"MobileNetV2"})
    metrics=["dense_clean_accuracy","model_clean_accuracy","prediction_agreement_pct","stable_correct_pct","degraded_pct","recovered_pct","persistent_error_pct"]
    np.testing.assert_allclose(e[metrics[3:]].sum(axis=1),100,atol=1e-8)
    no_recovery=summarize(e,["architecture"],metrics)
    c=pd.read_csv(root/"results_compression_exp8_final_strictsplit_benchmark/exp8_final_results.csv")
    c=c[(c.architecture=="mobilenetv2_cifar_stride1")&(c.protocol=="no_recovery")]
    q=c.pivot(index="seed",columns="sparsity",values="test_clean_accuracy")
    d=(q[.9]-q[0.]).rename("difference_pp").reset_index()
    d["comparison"]="MobileNetV2 CIFAR-10 90% no recovery minus dense"
    c10=summarize(d,["comparison"],["difference_pp"])
    contrasts.to_csv(out/"paired_factorial_intervals.csv",index=False)
    e[["architecture","seed"]+metrics].to_csv(out/"no_recovery_per_seed.csv",index=False)
    no_recovery.to_csv(out/"no_recovery_summary.csv",index=False)
    d.to_csv(out/"cifar10_no_recovery_per_seed.csv",index=False)
    c10.to_csv(out/"cifar10_no_recovery_interval.csv",index=False)
    return contrasts,no_recovery,c10
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("data_root");p.add_argument("output")
    a=p.parse_args();run(a.data_root,a.output)
