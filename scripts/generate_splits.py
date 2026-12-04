"""Generate and verify the original train/validation split from official CIFAR data.
No raw image data is redistributed. Uses the original NumPy RNG algorithm.
"""
import argparse, hashlib
from pathlib import Path
import numpy as np

EXPECTED = [{'dataset': 'CIFAR10', 'val_split_seed': 777, 'val_per_class': 500, 'train_indices_hash': '8fae0224de5cb342', 'val_indices_hash': '355afbea2c77875d'}, {'dataset': 'CIFAR100', 'val_split_seed': 777, 'val_per_class': 50, 'train_indices_hash': '1e4c3506fed1c45a', 'val_indices_hash': '2263dd6c39e6fd93'}]
def digest(x):
    return hashlib.sha256(np.asarray(x,dtype=np.int64).tobytes()).hexdigest()[:16]

def split(targets, classes, val_per_class, seed):
    targets=np.asarray(targets)
    rng=np.random.default_rng(seed)
    train_indices,val_indices=[],[]
    for c in range(classes):
        cls_idx=np.where(targets==c)[0].copy()
        rng.shuffle(cls_idx)
        val_indices.extend(cls_idx[:val_per_class].tolist())
        train_indices.extend(cls_idx[val_per_class:].tolist())
    rng.shuffle(train_indices)
    rng.shuffle(val_indices)
    return np.asarray(train_indices,dtype=np.int64),np.asarray(val_indices,dtype=np.int64)

if __name__=="__main__":
    from torchvision import datasets
    p=argparse.ArgumentParser()
    p.add_argument("--data-root",default="../data")
    p.add_argument("--out",type=Path,default=Path("splits"))
    p.add_argument("--download",action="store_true")
    a=p.parse_args()
    checked=[]
    for r in EXPECTED:
        data=getattr(datasets,r["dataset"])(root=a.data_root,train=True,download=a.download,transform=None)
        tr,va=split(data.targets,10 if r["dataset"]=="CIFAR10" else 100,int(r["val_per_class"]),int(r["val_split_seed"]))
        assert len(tr)==45000 and len(va)==5000
        assert len(np.unique(np.concatenate([tr,va])))==50000
        assert digest(tr)==r["train_indices_hash"] and digest(va)==r["val_indices_hash"],r
        checked.append((r["dataset"],tr,va))
    a.out.mkdir(parents=True,exist_ok=True)
    for name,tr,va in checked:
        np.savez_compressed(a.out/(name.lower()+"_split.npz"),train_indices=tr,val_indices=va,test_indices=np.arange(10000,dtype=np.int64))
        print(name,digest(tr),digest(va),"PASS")
