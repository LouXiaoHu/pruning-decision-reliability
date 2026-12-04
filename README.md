# Reliability of Image Classifiers under Global Magnitude Pruning: Architecture-Dependent Degradation and Recovery

Research code and figure reproduction — release candidate **v1.0.0**.

This study evaluates global unstructured magnitude pruning on ResNet-18 and MobileNetV2 using CIFAR-10/100. At 90% sparsity on CIFAR-100, fixed-duration recovery experiments compare four batch-normalization update regimes at epochs 5, 10, and 20 over seeds 42, 123, and 2024. Both architectures show lower clean accuracy and dense-reference agreement under conv/linear-only recovery than under full fine-tuning; the empirical APGD gain is substantial for ResNet-18 and small for MobileNetV2. Near-restored aggregate accuracy can coexist with changed predictions.

[View the fixed-epoch reliability figure (PDF)](figures/Fig02_fixed_epoch_reliability.pdf)

The twelve selected research notebooks are archived with execution outputs removed. The final manuscript's plotting data are included, along with scripts for independent data checks and regeneration of the original data split. No raw CIFAR images or model weights are included in this code package.

## Quick start: CPU figure reproduction

Unpack the code archive into a directory named `pruning-decision-reliability`, then run from that directory:

```bash
python -m pip install -r requirements_cpu_analysis.txt
python plot_final_figures.py
```

This regenerates six main vector PDF figures under `figures/` and two new supplementary class heatmaps under `supp_figures/`. It does not require a GPU or downloading CIFAR.

## Independently verify released results

Extract the dataset ZIP into a separate directory, e.g. `../research_data`, preserving the archive directory tree. Run:

```bash
python scripts/verify_results.py ../research_data
```

The verifier checks file SHA-256 values, historical source links for Exp15A/B, 108 sample-level paired summaries, class recall, fixed-epoch aggregates/contrasts, and 42 attack-mask records. It does not rerun inference or attacks.

## GPU environment

The observed export records Python 3.12.7, PyTorch 2.5.1+cu121, torchvision 0.20.1+cu121, CUDA runtime 12.1 and cuDNN 9.1.0. See `environment/experiment_environment.txt` for the environment snapshot and `environment/autoattack_install_source.json` for the exact AutoAttack commit. Current machine information is not proof that all historical runs used identical hardware.

```bash
conda env create -f environment.yml
conda activate pruning-decision-reliability
python -m pip install torch==2.5.1 torchvision==0.20.1 --index-url https://download.pytorch.org/whl/cu121
python -m pip install -r requirements.txt
python -m ipykernel install --user --name pruning-decision-reliability --display-name "Pruning decision reliability"
```

A compatible NVIDIA driver and Git are needed for GPU experiments and the pinned AutoAttack installation. These installation instructions are based on the recorded environment; a fresh GPU environment has not been provisioned or end-to-end trained as part of release preparation. `requirements.txt` intentionally omits unrelated packages from the original full Conda export.

## Full experiments

Use an isolated experiment working directory. Do not run training notebooks inside the immutable downloaded archive. The notebooks use original relative output paths and `DATA_ROOT="../data"` by default. Copy the notebook to the workspace root before opening it in Jupyter. See [REPRODUCTION](docs/REPRODUCTION.md) and [EXPERIMENT_MAPPING](docs/EXPERIMENT_MAPPING.md).

Official data: https://www.cs.toronto.edu/~kriz/cifar.html. The split generator checks the original ordered-index hashes; it must be run against the official CIFAR training labels.

## Data and code availability

- Dataset: pending authorized Zenodo publication; fill the actual version-specific DOI.
- Checkpoints: separate model export, pending authorized publication.
- Code release: v1.0.0, pending repository upload and final author review.

The release is a prepared archive, not an assertion of publication or an assigned DOI. See `RELEASE_STATUS.md` and `CITATION.cff`. License must be approved by the authors/institution before public distribution. No license grant is made by this draft.
