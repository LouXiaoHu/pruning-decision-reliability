"""Recompute and compare the six-file interval-analysis extension."""
from pathlib import Path
import argparse, tempfile
import pandas as pd
from analyze_intervals import run
def verify(root,ref):
    with tempfile.TemporaryDirectory() as tmp:
        run(root,tmp)
        for p in Path(tmp).glob("*.csv"):
            pd.testing.assert_frame_equal(pd.read_csv(p),pd.read_csv(Path(ref)/p.name),check_exact=False,rtol=1e-12,atol=1e-12)
    print("PASS: archived-data interval and no-recovery summaries.")
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("data_root");p.add_argument("reference_dir")
    a=p.parse_args();verify(a.data_root,a.reference_dir)
