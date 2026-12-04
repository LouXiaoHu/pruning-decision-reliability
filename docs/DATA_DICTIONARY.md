# Data dictionary

## Units and identifiers
Accuracy, recall, prediction agreement and correctness-transition rates are percentages (0–100) unless a field explicitly denotes a count or fraction. `*_delta_pp` and paired contrasts use percentage points. `sparsity` is a 0–1 weight-mask fraction, while `sparsity_percent` is a percentage. `epsilon` and `test_epsilon` are radii in raw pixel space [0,1]. Mean and SD are over training seeds; SD is the sample SD unless source files state otherwise. Repeated epochs and class records are descriptive, not independent training replicates. Empty cells mean the corresponding metric was not recorded/applicable (e.g. test columns at non-test epochs); do not interpret them as zeros.

| Core field | Definition |
|---|---|
| architecture | Original model identifier: resnet18_cifar or mobilenetv2_cifar_stride1 |
| arch | Human-readable architecture label in paper plotting inputs |
| seed | Training random seed; 42, 123, 2024 |
| protocol / mode | Recovery strategy identifier and corresponding update regime |
| source | Source experiment or dense reference in decision analysis |
| epoch / selected_epoch | Fixed recovery epoch or validation-selected checkpoint epoch |
| lr | Initial learning rate |
| n / test_n | Number of evaluated samples |
| sample_id / test_index | Zero-based index in the official CIFAR test order |
| true_label / prediction | Ground-truth / predicted integer class ID |
| correct | Whether prediction equals true label |
| dense_prediction / model_prediction | Predictions of the dense reference and compared model |
| dense_correct / model_correct | Corresponding correctness indicator |
| prediction_agreement_pct | Share of equal predicted labels, including identical wrong predictions |
| stable_correct_pct | Both models correct, as percentage of all test images |
| degraded_pct | Dense correct, compared model incorrect; class-level rows use the class denominator |
| recovered_pct | Dense incorrect, compared model correct |
| persistent_error_pct | Both incorrect, potentially different incorrect labels |
| transition | Mutually exclusive stable_correct/degraded/recovered/persistent_error state |
| dense_clean_accuracy / model_clean_accuracy | Ground-truth accuracy on clean test images |
| clean_delta_pp | Compared minus dense clean accuracy in per-model files; conv/linear-only minus Full FT in paired contrast files |
| apgd_accuracy / test_robust_accuracy | Empirical adversarial accuracy against the recorded attacks and budget |
| test_conditional_robust_accuracy | Robust accuracy conditional on clean correctness |
| class_id | CIFAR-100 integer class label |
| dense_recall / model_recall | Correct predictions within a class divided by its class count, in percent |
| recall_delta_pp | Compared recall minus dense recall |
| true_class_margin | True-label logit minus largest other-class logit |
| margin_delta | Compared minus dense true-class logit margin |
| confidence / entropy | Original per-image probability-derived diagnostic fields (see notebook computation) |
| mask_valid / mask_violations | Recorded validity of fixed pruning mask and violation count |
| state_dict_digest | Original state-dictionary identifier, not whole-file SHA-256 |
| checkpoint_sha256 | SHA-256 of original serialized checkpoint file |
| train_indices_hash / val_indices_hash | First 16 hex characters of SHA-256 of ordered int64 index bytes |
| config_id | Historical experiment configuration identifier; see path normalization note |
| test_evaluated | Whether this checkpoint has a formal test evaluation |
| original_sha256 / released_sha256 | Original source bytes and release bytes SHA-256 in provenance table |

## Recovery identifiers
`full_finetune`: update convolutional/linear weights, BN affine and running statistics.
`freeze_bn_stats_only`: freeze BN running statistics, update affine and convolutional/linear weights.
`freeze_bn_affine_only`: freeze BN affine, update running statistics and convolutional/linear weights.
`conv_linear_only`: update only convolutional/linear weights; freeze both BN components.
`no_recovery`: evaluate the pruned initialization. LR suffixes identify the original learning rates.

## NPZ attack-mask archives (Exp13B)
Each of six files has 10,000 `test_index` entries and Boolean arrays `clean_ok`, `pgd_alpha_0.25`, `pgd_alpha_0.5`, `pgd_alpha_1`, `pgd_union`, `apgd_ok`, `joint_ok`. True indicates the sample remained correct for the recorded condition. `pgd_union` is the logical AND of the three step-size correctness masks; `joint_ok` is the AND of `pgd_union` and `apgd_ok`. Mean Boolean values ×100 yield the recorded accuracies. Load with `numpy.load(..., allow_pickle=False)`.

## File schemas
`CSV_SCHEMA_INDEX.csv` lists every distinct CSV schema with its example filename and number of files. Names and field order are taken from the actual release, not inferred. Additional source-specific fields (e.g. selection tolerances, attack gradients, audit flags and configuration fields) retain their original notebook definitions; use the matching experiment notebook and configuration JSON for their precise interpretation.

## Data provenance
The original relative directory structure is preserved. `SOURCE_PROVENANCE.csv` tracks the source archive/member, original/released SHA-256 and transformation. The original workspace prefix is replaced by `./` in path-bearing records. Neither metrics nor model state digests are rewritten. The released Exp14 configuration retains the historical `config_id` even though path normalization changes the recomputed content ID. The code package includes a narrow exact-byte compatibility check for the known released file. See the release status for remaining steps.
