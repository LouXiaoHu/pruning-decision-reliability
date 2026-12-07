# Prediction Preservation and Adversarial Reliability of Pruned Image Classifiers

Research code and figure-reproduction materials — **release candidate v1.1.0-rc3**.

This repository accompanies the manuscript *Prediction Preservation and Adversarial Reliability of Pruned Image Classifiers: An Empirical Study of Model-Dependent Recovery Trade-offs*, prepared for submission to *Machine Vision and Applications*.

The study evaluates global unstructured magnitude pruning on ResNet-18 and MobileNetV2 using CIFAR-10 and CIFAR-100. The controlled CIFAR-100 recovery experiments compare four batch-normalization (BN) update regimes at 90% sparsity, matched initial learning rates, fixed recovery epochs (5, 10 and 20), and seeds 42, 123 and 2024. The analysis includes clean accuracy, empirical adversarial accuracy, prediction agreement, correctness transitions and class-wise recall. A separate ViT-Tiny experiment extends the analysis to a Transformer under its documented training recipe; it is a descriptive cross-family case study, not a controlled causal comparison of architecture families.

## Repository contents

- `notebooks/`: 13 research notebooks covering the benchmark, controlled recovery, attack audits, decision-level analysis and ViT-Tiny extension.
- `scripts/`: split-generation, result-verification and checkpoint-export utilities.
- `figure_data/`: tabular inputs used by the manuscript figures.
- `figures/` and `supp_figures/`: manuscript and supplementary figure PDFs.
- `reviewer_analysis/`: dense-model agreement and BN factorial contrasts, with reference CSVs.
- `plot_final_figures.py` and `plot_exp16_supplement.py`: figure regeneration.
- `docs/`: experiment mapping, reproduction instructions, data dictionary, schema and figure provenance.
- `environment/`: recorded environment information and AutoAttack source reference.


## Quick start: CPU figure reproduction

From the repository root:

```bash
python -m pip install -r requirements_cpu_analysis.txt
python plot_final_figures.py
python plot_exp16_supplement.py
```

This regenerates six main PDF figures and four supplementary PDFs (S11–S14). It does not require a GPU or downloading CIFAR images. PDF bytes can vary with installed fonts and Matplotlib versions.

## Independently verify archived results

Extract the separately archived research-data package into a directory, for example `../research_data`, preserving its directory structure. Then run:

```bash
python scripts/verify_results.py ../research_data
```

The verifier checks the source records and released result summaries described in `docs/REPRODUCTION.md`. It does not rerun model inference or adversarial attacks.

To verify the integrity of this code release itself:

```bash
python scripts/verify_release_manifest.py
```

## Dense-model agreement and BN factorial contrasts

Use the original CNN research-result ZIP and the formal Exp16 result ZIP (without changing their member paths):

```bash
python reviewer_analysis/analyze_review.py /path/to/cnn_results.zip /path/to/exp16_formal_results.zip ./analysis_output
```

The four output CSVs correspond to supplementary Tables S15–S16 and the BN interaction table in the manuscript. Reference CSVs are provided in `reviewer_analysis/`. The analysis uses archived predictions and seed-level metrics, without training or attacks.

## GPU environment

The recorded environment snapshot is in `environment/experiment_environment.txt`; the AutoAttack source commit is recorded in `environment/autoattack_install_source.json`.

A representative environment setup is:

```bash
conda env create -f environment.yml
conda activate pruning-decision-reliability
python -m pip install torch==2.5.1 torchvision==0.20.1 --index-url https://download.pytorch.org/whl/cu121
python -m pip install -r requirements.txt
python -m ipykernel install --user --name pruning-decision-reliability --display-name "Pruning decision reliability"
```

A compatible NVIDIA driver and Git are needed for GPU experiments and the pinned AutoAttack installation. The environment is based on the recorded experimental setup. A fresh installation and end-to-end GPU reproduction have not been independently verified.

## Full experiments

Use an isolated working directory. The notebooks retain their experiment-specific relative output paths and may use `DATA_ROOT="../data"` by default. Copy the notebook into the intended working directory before opening it in Jupyter. Consult:

- [Experiment mapping](docs/EXPERIMENT_MAPPING.md)
- [Reproduction guide](docs/REPRODUCTION.md)
- [Data dictionary](docs/DATA_DICTIONARY.md)

The split-generation script checks the expected ordered-index hashes against the official CIFAR training labels. The raw CIFAR images and labels are not included in this repository.

### Experiment 16: ViT-Tiny

`notebooks/Experiment16_ViT_Tiny_CIFAR100_Decision_Reliability.ipynb` contains the CIFAR-100 ViT-Tiny extension. Its default mode is `formal`; inspect the configuration cell before execution. The notebook documents `smoke`, `pilot` and `formal` modes, the seed policy, the separate Transformer recipe and the limits on cross-family interpretation. Smoke outputs are pipeline checks only and must not be used as manuscript evidence.

## Data, checkpoints and availability

- Raw CIFAR data are obtained separately from the official CIFAR distribution.
- Research-result datasets and model checkpoints are separate from this code repository.
- The model-export utility documents the checkpoint inventory; model weights are not included here.
- Zenodo archive: pending publication.
- Code licensing is pending rights-holder approval; see `LICENSE_PENDING.md`.

## Citation

Please cite the associated manuscript after its bibliographic details are final. Software citation metadata is provided in `CITATION.cff`.

## Research transparency
AI-assisted tools were used in code development and review, debugging, statistical consistency checks and documentation. The authors conducted the model training and evaluation and are responsible for verification of the analyses and results. See the manuscript for the full disclosure.

## Release status

Version 1.1.0-rc3 is a release candidate. See `RELEASE_STATUS.md` for publication status.

## Integrity files

`MANIFEST.csv` and `SHA256SUMS.txt` cover all release files except the two inventory files themselves (to avoid self-referential hashes). Run `python scripts/verify_release_manifest.py` from any location; the script resolves the repository root from its own path.

## Exploratory intervals and no-recovery summaries

Extract the matching research dataset ZIP and run:

```bash
python reviewer_analysis/analyze_intervals.py /path/to/extracted_dataset ./interval_output
```

Reference outputs are in `reviewer_analysis/`. These are three-seed exploratory Student-t intervals, not multiplicity-adjusted confirmatory tests. See Tables 6, S17 and S18 of the manuscript. The stats-freezing factor changes both normalization mode and running-buffer updates.

To verify the additional reference CSVs without modifying them:

```bash
python reviewer_analysis/verify_intervals.py /path/to/extracted_dataset reviewer_analysis
```
