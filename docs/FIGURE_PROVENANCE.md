# Figure provenance and reproducibility — final manuscript

Run `python plot_final_figures.py` with numpy, pandas and matplotlib to recreate the six main PDF figures and S11/S12.
The four earlier main figures have been moved to `legacy_figures/` for traceability; the original ten supplementary figures are unchanged.

| Final figure | Data source | Operation |
|---|---|---|
| Fig. 1 | Stage 2 supplementary Tables S1–S2, no-recovery rows | Redrawn using the published two-decimal aggregate means and SDs. Numeric sparsity axis. |
| Fig. 2 | Exp15A/15B `per_seed_summary.csv` | Three-seed mean and sample SD for 24 conditions; same vertical scale across architectures for each metric. |
| Fig. 3 | Exp15A/15B per-seed records | Within-seed Conv/Linear-only minus Full FT, recomputed before averaging; 18 repeated seed-epoch observations. |
| Fig. 4 | Exp15A/15B prediction CSVs and per-seed summary | Four mutually exclusive transitions; three-seed mean at each epoch. |
| Fig. 5 | Exp15A/15B prediction CSVs | Class recall change relative to dense, average each class over three seeds; min/max whiskers, IQR and median; epoch 20. |
| Fig. 6 | Stage 2 supplementary Table S6 | Original validation-selected CIFAR-100 ResNet-18 radius sweep, using two-decimal means and SDs. Right panel is ratio of means, not mean per-seed ratio. |
| Fig. S11/S12 | Exp15A/15B per-class results | All 100 classes × 12 conditions per architecture, identical color scale. |

No synthetic experimental points, reconstructed distributions or interpolated missing runs are used.
The full per-image prediction and paired CSV archives are retained in the original Exp15A/15B results archives; they are not duplicated in this compact Overleaf package.
`source_tables/` preserves the submitted summary, configuration, audit, per-class and manifest files. `figure_data/` contains the normalized inputs actually used by the plotting script.
The original Stage 2 Tables S1–S7, Figs. S1–S10, bibliography, declarations and author metadata are retained.
