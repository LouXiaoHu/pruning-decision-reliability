# Reproduction guide

## 1. CPU-only checks
Install `requirements_cpu_analysis.txt`. Run `python plot_final_figures.py` from the code root; the script uses `figure_data/` and writes six main PDFs and two supplementary PDFs (S11–S12). These inputs reproduce the reported two-decimal aggregates for Figs. 1 and 6 and the per-seed/per-class fixed-epoch records for Figs. 2–5. The release test reproduced all eight files; exact PDF bytes can differ across fonts and Matplotlib versions.

Extract the dataset into `research_data/`. Execute `python scripts/verify_results.py /path/to/research_data`. No GPU or CIFAR image downloads are required. `SOURCE_PROVENANCE.csv` distinguishes original source-file SHA-256 from released file SHA-256. Thirteen path-bearing text files replace only the original workspace prefix with `./`. All other experimental source bytes are unchanged. Historical hashes embedded in experiment configurations are intentionally not replaced by release hashes.

## 2. Split generation
From the code root, after installing torchvision, run
```
python scripts/generate_splits.py --data-root /path/to/data --out splits
```
Add `--download` only if you want torchvision to obtain official data. It regenerates the original ordered train/validation indices, checks the recorded 16-hex-character hashes for both datasets, and writes two NPZ files only after both checks succeed. Raw CIFAR images and labels are required for split regeneration. Do not replace the expected hashes if a mismatch occurs.

## 3. Model checkpoints and archived evaluation
When the five model ZIPs are available, extract them into a separate staging directory, preserving their `results_*` trees. The per-ZIP checksum file is named `MODEL_SHA256SUMS.csv`; save each copy separately or use the combined `MODEL_MANIFEST.csv` before overlaying model files. Verify checksums against that manifest. Do not load untrusted pickle-based checkpoints.
For archived inference, copy the dataset's original `results_*` directories and the matching checkpoint trees into a fresh workspace. Copy the intended notebook from `notebooks/` into the workspace root; open it with the correct Jupyter kernel and check the actual working directory. Set the data root to your local CIFAR cache. Use separate copies for new training and evaluation to avoid overwrite or unintended resume. The stored data and original experiment outputs should remain immutable.

## 4. Notebook order and dependencies
| Order | Notebook prefix | Requires |
|---|---|---|
| 1 | Compression_Experiment8R | CIFAR-10 |
| 2 | Compression_Experiment8C100 | CIFAR-100 |
| 3 | Compression_Experiment9E | Exp8R and 8C100 formal results and checkpoints |
| 4 | Compression_Experiment10 | Exp8C100 dense models and source records |
| 5 | Compression_Experiment11 | Exp8C100 and Exp10 checkpoints and result tables |
| 6 | Experiment12_Fixed | Exp8C100 dense models and source records |
| 7 | Experiment12_Manuscript | Exp12 fixed-epoch CSV |
| 8 | Experiment13_M2 | Exp12 epoch-20 checkpoints |
| 9 | Experiment13B | Exp12 epoch-20 checkpoints and original attack settings |
| 10 | Experiment14 | Exp8C100 dense model/checkpoint sources |
| 11 | Experiment15A v2 | Exp8C100 and Exp12 original dense/fixed-epoch checkpoints and results |
| 12 | Experiment15B v2 | Exp8C100 and Exp14 dense/fixed-epoch checkpoints, initialization masks, training/evaluation JSON records |
| 13 | Experiment16_ViT_Tiny | CIFAR-100, ViT-Tiny notebook and its documented separate training recipe |

Experiment 16 is a descriptive Transformer extension, not a controlled comparison of BN update regimes across CNNs and ViT. Follow the notebook's own `smoke`, `pilot` and `formal` instructions; do not use smoke outputs as scientific results.

Check the configuration cells before running. Formal and smoke flags differ by notebook; smoke results are for execution checks only and must not be used as paper evidence. Exp10/12 retain the original reused Exp8C100 function cells and historical variable naming. Do not mistake the earlier setup headings for a second requested baseline training run.

The public 15B notebook keeps the original config identity and state/mask/marker checks. Its public-release compatibility branch accepts only the exact known path-normalized historical config bytes and recomputed normalized digest, then uses the historical ID to link checkpoint metadata. A newly trained Exp14 run has a new configuration ID; for that separate experiment, set the notebook's EXPECTED_EXP14_CONFIG_ID to the independently verified new run ID. Never relabel newly trained files as the historical run or change the expected ID to bypass a mismatch.

## 5. ViT figures and additional statistical analysis

Run `python plot_exp16_supplement.py` to regenerate Figs. S13–S14 from the archived Exp16 plotting inputs.

Run `python reviewer_analysis/analyze_review.py /path/to/cnn_results.zip /path/to/exp16_formal_results.zip ./analysis_output` to reproduce the four CSVs in `reviewer_analysis/`. The input ZIPs must preserve the original CNN result directories and the Exp16 `seed*/` paths. Dense agreement pairs share models; the BN contrasts use three seed-level values per condition. Neither is an independent rerun of model inference.

## Scope of verification
All selected Python code cells compile, notebooks pass schema validation, the CPU verification script and plotting script were executed successfully against these data, and the exporter was tested on a small fixture. Historical model files are represented by a 357-file inventory only, not included in this release. Real GPU inference, a clean installation of all pinned dependencies, exact ordered-index regeneration with official CIFAR files, and full training/attack reproduction have not been executed during packaging.

RC2 checks: all 82 original executable notebook cells retain their AST and non-comment token sequence. The four archived-data analysis CSVs were recomputed and matched the manuscript reference CSVs to numerical precision. Both figure-generation scripts completed in a separate workspace; archived figure files remain unchanged.
