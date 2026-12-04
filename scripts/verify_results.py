"""Verify released research data without GPU or original CIFAR images."""
import argparse
from pathlib import Path
import hashlib
import json
import numpy as np
import pandas as pd

def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for b in iter(lambda:f.read(1024*1024),b""):
            h.update(b)
    return h.hexdigest()

def close(a,b,atol=1e-8):
    np.testing.assert_allclose(a,b,rtol=0,atol=atol,equal_nan=True)

def main(root):
    root=Path(root)
    provenance=pd.read_csv(root/"SOURCE_PROVENANCE.csv",dtype=str)
    assert not provenance.path.duplicated().any()
    for r in provenance.itertuples(index=False):
        path=root/r.path
        assert path.is_file() and sha(path)==r.released_sha256,r.path
        assert path.stat().st_size==int(r.released_bytes),r.path
        if r.transformation=="none":
            assert r.released_sha256==r.original_sha256,r.path
    print("Verified released source files:",len(provenance))
    dirs={
        "exp11":root/"results_compression_exp11_decision_reliability/formal",
        "exp15a":root/"results_compression_exp15a_resnet18_fixed_epoch_decision_reliability_v2/formal",
        "exp15b":root/"results_compression_exp15b_mobilenetv2_fixed_epoch_decision_reliability/formal"}
    files={
        "exp8":root/"results_compression_exp8c100_cifar100_paper_fullrerun_v1/exp8c100_final_results.csv",
        "exp12":root/"results_compression_exp12_fixed_epoch_control/formal/exp12_fixed_epoch_results.csv",
        "exp14":root/"results_compression_exp14_mobilenetv2_fixed_epoch_control/formal/exp14_fixed_epoch_results.csv"}
    original=provenance.set_index("path").original_sha256.to_dict()
    def original_hash(path):return original[path.relative_to(root).as_posix()]
    for pre,source in [("exp15a","exp12"),("exp15b","exp14")]:
        cfg=json.loads((dirs[pre]/(pre+"_config.json")).read_text())
        for x in ("exp8",source):
            assert cfg[x+"_csv_sha256"]==original_hash(files[x]),(pre,x)
        if source=="exp14":
            for key,fn in [("exp14_config_sha256","exp14_config.json"),("exp14_fixed_test_csv_sha256","exp14_fixed_test_results.csv"),("exp14_completeness_sha256","exp14_completeness.json")]:
                assert cfg[key]==original_hash(files[source].parent/fn),key
        f=pd.read_csv(files[source]);f=f[f.test_evaluated==True]
        p=pd.read_csv(dirs[pre]/(pre+"_per_seed_summary.csv"))
        m=p.merge(f,on=["architecture","seed","epoch","protocol"],validate="one_to_one")
        assert len(m)==36
        close(m.model_clean_accuracy,m.test_clean_accuracy)
        close(m.apgd_accuracy,m.test_robust_accuracy)
        assert (m.model_state_dict_digest==m.state_dict_digest).all()
        print(pre,"36 APGD/clean links and historical source digests verified")
    totals=[]
    for pre,d in dirs.items():
        t=pd.read_csv(d/(pre+"_per_seed_summary.csv"))
        c=pd.read_csv(d/(pre+"_per_class_recall.csv"))
        assert len(t)==36 and len(c)==3600
        count=0
        for r in t.itertuples(index=False):
            if pre=="exp11":
                tag=f"{r.architecture}_seed{r.seed}_{r.source}_{r.protocol}"
                dense=d/f"{r.architecture}_seed{r.seed}_dense_baseline.csv"
                other=d/(tag+".csv")
                pair=d/("exp11_paired_"+tag+".csv")
                condition=(c.architecture==r.architecture)&(c.seed==r.seed)&(c.source==r.source)&(c.protocol==r.protocol)
            else:
                tag=f"seed{r.seed}_{r.protocol}_epoch{r.epoch:02d}"
                dense=d/"predictions"/f"dense_seed{r.seed}.csv"
                other=d/"predictions"/(tag+".csv")
                pair=d/"paired"/(tag+".csv")
                condition=(c.seed==r.seed)&(c.epoch==r.epoch)&(c.protocol==r.protocol)
            a,b,q=(pd.read_csv(f) for f in (dense,other,pair))
            assert len(a)==len(b)==len(q)==10000
            np.testing.assert_array_equal(a.sample_id,np.arange(10000))
            np.testing.assert_array_equal(a.sample_id,b.sample_id)
            np.testing.assert_array_equal(a.sample_id,q.sample_id)
            np.testing.assert_array_equal(a.true_label,b.true_label)
            np.testing.assert_array_equal(a.true_label,q.true_label)
            np.testing.assert_array_equal(a.prediction,q.dense_prediction)
            np.testing.assert_array_equal(b.prediction,q.model_prediction)
            y=a.true_label.to_numpy()
            ac=a.prediction.to_numpy()==y;bc=b.prediction.to_numpy()==y
            np.testing.assert_array_equal(ac,a.correct.astype(bool))
            np.testing.assert_array_equal(bc,b.correct.astype(bool))
            sc=ac&bc;dg=ac&~bc;rc=~ac&bc;pe=~ac&~bc
            np.testing.assert_array_equal(q.transition,np.select([sc,dg,rc,pe],["stable_correct","degraded","recovered","persistent_error"],default="invalid"))
            for k,v in {"dense_clean_accuracy":ac.mean()*100,"model_clean_accuracy":bc.mean()*100,
                        "prediction_agreement_pct":(a.prediction==b.prediction).mean()*100,
                        "stable_correct_pct":sc.mean()*100,"degraded_pct":dg.mean()*100,
                        "recovered_pct":rc.mean()*100,"persistent_error_pct":pe.mean()*100,
                        "clean_delta_pp":(bc.mean()-ac.mean())*100}.items():
                close(v,getattr(r,k))
            # CSV round-trip precision for logit data.
            delta=b.true_class_margin.to_numpy()-a.true_class_margin.to_numpy()
            close(delta,q.margin_delta,2e-5)
            close(delta.mean(),r.margin_delta_mean,2e-5)
            cq=c.loc[condition].sort_values("class_id")
            assert len(cq)==100
            np.testing.assert_array_equal(cq.class_id,np.arange(100))
            for j,cr in enumerate(cq.itertuples(index=False)):
                ix=y==j
                assert ix.sum()==cr.n==100
                close(100*ac[ix].mean(),cr.dense_recall)
                close(100*bc[ix].mean(),cr.model_recall)
                close(100*(bc[ix].mean()-ac[ix].mean()),cr.recall_delta_pp)
                close(100*dg[ix].mean(),cr.degraded_pct)
            count+=1
        totals.append(count)
        if pre!="exp11":
            metrics=["model_clean_accuracy","apgd_accuracy","prediction_agreement_pct","degraded_pct","recovered_pct","stable_correct_pct","persistent_error_pct"]
            ag=t.groupby(["epoch","protocol"])[metrics].agg(["mean","std"])
            ag.columns=["_".join(col) for col in ag.columns]
            ag=ag.reset_index().merge(pd.read_csv(d/(pre+"_aggregate_mean_sd.csv")),on=["epoch","protocol"],suffixes=("_new","_saved"),validate="one_to_one")
            assert len(ag)==12
            for k in [f"{v}_{s}" for v in metrics for s in ["mean","std"]]:close(ag[k+"_new"],ag[k+"_saved"])
            contrast=t[t.protocol.str.startswith("conv_linear_only")].merge(t[t.protocol.str.startswith("full_finetune")],on=["seed","epoch"],suffixes=("_c","_f"),validate="one_to_one")
            contrast=contrast.merge(pd.read_csv(d/(pre+"_paired_differences.csv")),on=["seed","epoch"],validate="one_to_one")
            assert len(contrast)==9
            for name,col in {"clean_delta_pp":"model_clean_accuracy","apgd_delta_pp":"apgd_accuracy","agreement_delta_pp":"prediction_agreement_pct","degraded_delta_pp":"degraded_pct","recovered_delta_pp":"recovered_pct"}.items():
                close(contrast[col+"_c"]-contrast[col+"_f"],contrast[name] if name!="clean_delta_pp" else contrast[name])
        print(pre,"verified",count,"paired sample analyses and class-level records")
    d=root/"results_exp13b_pgd_step_size_audit/formal"
    t=pd.read_csv(d/"exp13b_summary.csv")
    count=0
    for path in sorted(d.glob("*.npz")):
        seed=int(path.stem.split("_")[0][4:])
        protocol=path.stem.split("_epoch20_",1)[1]
        with np.load(path,allow_pickle=False) as a:
            np.testing.assert_array_equal(a["test_index"],np.arange(10000))
            np.testing.assert_array_equal(a["pgd_union"],a["pgd_alpha_0.25"]&a["pgd_alpha_0.5"]&a["pgd_alpha_1"])
            np.testing.assert_array_equal(a["joint_ok"],a["pgd_union"]&a["apgd_ok"])
            rows=t[(t.seed==seed)&(t.protocol==protocol)]
            assert len(rows)==7
            for r in rows.itertuples(index=False):
                assert r.n==10000
                close(r.accuracy_pct,100*a[r.metric].mean())
                count+=1
    assert count==42
    print("Exp13B verified",count,"attack-mask accuracy records")
    print("PASS: all checks completed. This does not rerun training or attacks.")
if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("data_root",type=Path)
    main(parser.parse_args().data_root)
