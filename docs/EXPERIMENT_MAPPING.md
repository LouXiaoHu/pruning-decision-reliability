# Experiment mapping

Original output-directory names are retained for notebook compatibility. Main figures and table numbers follow the 21-page final proofread manuscript.

| Experiment | Result directory | Evidence |
|---|---|---|
| 8R | `results_compression_exp8_final_strictsplit_benchmark` | CIFAR-10 benchmark; Fig. 1, Table 3, Supplementary S1/S3 |
| 8C100 | `results_compression_exp8c100_cifar100_paper_fullrerun_v1` | CIFAR-100 benchmark; Fig. 1, Table 3, S2/S3 |
| 9E | `results_compression_exp9e_threat_radius_sensitivity_paper_v1` | Threat-radius sensitivity; Fig. 6, S6 |
| 10 | `results_compression_exp10_bn_lr_control/formal` | Controlled BN/LR ablation; Table 4 |
| 11 | `results_compression_exp11_decision_reliability/formal` | Validation-selected decision analysis; S4/S5 and associated supplementary figures |
| 12 | `results_compression_exp12_fixed_epoch_control/formal` | ResNet-18 matched fixed-epoch evaluation; Table 5; inputs to 13/13B/15A |
| 12 analysis | `exp12_manuscript_outputs` | Fixed-epoch statistical summaries and audit |
| 13 | `results_exp13_m2_attack_validity` | Strengthened APGD; Table 6 |
| 13B | `results_exp13b_pgd_step_size_audit/formal` | Independent PGD and joint correctness; Table 6 |
| 14 | `results_compression_exp14_mobilenetv2_fixed_epoch_control/formal` | MobileNetV2 matched fixed-epoch evaluation; Table 5; input to 15B |
| 15A v2 | `results_compression_exp15a_resnet18_fixed_epoch_decision_reliability_v2/formal` | ResNet-18 paired decision metrics; Figs. 2–5, Table 5, S8–S12 |
| 15B v2 | `results_compression_exp15b_mobilenetv2_fixed_epoch_decision_reliability/formal` | MobileNetV2 paired decision metrics; Figs. 2–5, Table 5, S9–S12 |

| 16 | `results_compression_exp16_vit_tiny_extension` | CIFAR-100 ViT-Tiny extension; dense, no-recovery and epoch-20 full fine-tuning; descriptive cross-family case study; results archive is separate |

`paper_artifacts/figure_data` and `paper_artifacts/source_tables` are the final paper's plotting inputs and accompanying tables, not additional independent experiments.


Experiment 16 uses a separate ViT-Tiny training recipe. It is not a matched BN-factorial comparison with the CNN experiments. The notebook documents its own seeds, validation-based dense-checkpoint selection and attack settings. Experiment 17 is not part of this release candidate.
