"""CPU-only analyses of archived Exp15A/B and Exp16 results; no training or attacks."""
import argparse, zipfile, itertools
from pathlib import Path
import pandas as pd
import numpy as np

def run(data_zip, vit_zip, output):
    out=Path(output); out.mkdir(parents=True,exist_ok=True)
    seeds=[42,123,2024]
    pairs=[]; effects=[]
    with zipfile.ZipFile(data_zip) as cnn, zipfile.ZipFile(vit_zip) as vit:
        for arch, prefix, experiment in [
            ("ResNet-18","results_compression_exp15a_resnet18_fixed_epoch_decision_reliability_v2/formal","exp15a"),
            ("MobileNetV2","results_compression_exp15b_mobilenetv2_fixed_epoch_decision_reliability/formal","exp15b"),
            ("ViT-Tiny",None,None)]:
            pred={}
            for s in seeds:
                z=cnn if prefix else vit
                name=f"{prefix}/predictions/dense_seed{s}.csv" if prefix else f"seed{s}/predictions/dense.csv"
                with z.open(name) as f: p=pd.read_csv(f).sort_values("sample_id").reset_index(drop=True)
                assert len(p)==10000 and np.array_equal(p.sample_id,np.arange(10000))
                assert p.prediction.between(0,99).all()
                pred[s]=p
            for a,b in itertools.combinations(seeds,2):
                assert np.array_equal(pred[a].true_label,pred[b].true_label)
                pairs.append(dict(architecture=arch,seed_a=a,seed_b=b,agreement_pct=100*np.mean(pred[a].prediction==pred[b].prediction)))
            if prefix:
                with cnn.open(f"{prefix}/{experiment}_per_seed_summary.csv") as f: d=pd.read_csv(f)
                protocols=["full_finetune","freeze_bn_stats_only","freeze_bn_affine_only","conv_linear_only"]
                metrics=["model_clean_accuracy","apgd_accuracy","prediction_agreement_pct","degraded_pct","recovered_pct"]
                for s,e in itertools.product(seeds,[5,10,20]):
                    p=d[(d.seed==s)&(d.epoch==e)].set_index("protocol")
                    assert len(p)==4
                    for m in metrics:
                        a,b,c,h=[float(p.loc[k+"_lr1e-03",m]) for k in protocols]
                        assert np.isfinite([a,b,c,h]).all()
                        effects.append(dict(architecture=arch,seed=s,epoch=e,metric=m,statistics_effect_pp=((b-a)+(h-c))/2,affine_effect_pp=((c-a)+(h-b))/2,interaction_pp=h-b-c+a))
    dp=pd.DataFrame(pairs); df=pd.DataFrame(effects)
    da=dp.groupby("architecture",sort=False).agreement_pct.agg(["mean","min","max"]).reset_index()
    ag=df.groupby(["architecture","epoch","metric"],sort=False)[["statistics_effect_pp","affine_effect_pp","interaction_pp"]].agg(["mean","std"])
    ag.columns=["_".join(x) for x in ag.columns]; ag=ag.reset_index()
    dp.to_csv(out/"dense_seed_pairs.csv",index=False)
    da.to_csv(out/"dense_agreement_summary.csv",index=False)
    df.to_csv(out/"bn_factorial_per_seed.csv",index=False)
    ag.to_csv(out/"bn_factorial_summary.csv",index=False)
    return dp,da,df,ag

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("cnn_zip"); p.add_argument("vit_zip"); p.add_argument("output")
    a=p.parse_args(); run(a.cnn_zip,a.vit_zip,a.output)
