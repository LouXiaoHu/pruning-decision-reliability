# Release status — v1.0.0 candidate

The code and data packages are prepared for author review; they are not published. No GitHub URL or Zenodo DOI has been invented. Before public release, confirm the institution's permission, the contributor list and license terms. Use a proper LICENSE file only after the relevant rights holder authorizes it. A CC BY 4.0 license may be considered for original data and MIT/Apache-2.0 for original code, subject to permission and third-party notices. CIFAR and AutoAttack are external dependencies with their own terms.

Checks executed during preparation:
- 459 source files verified; 13 path-bearing records normalized, original and release SHA-256 recorded.
- 12 notebook structures and Python code cells validated (non-experimental invalid environment cell removed).
- 108 paired analyses and associated 10,800 class rows checked; fixed-epoch source links, mean/SD and contrasts checked.
- 42 attack-mask accuracy records verified.
- Six core and two supplemental PDFs regenerated.
- Checkpoint exporter tested against a small artificial file fixture only.

Outstanding:
- Actual model export: 357 files, about 14.04 GiB; 117 historical file SHA-256 checks available.
- Actual split generation on official CIFAR training labels.
- Fresh GPU environment installation and end-to-end training/inference not tested here.
- Review serialized checkpoints for internal metadata before any public distribution. No model contents were inspected or modified.
- Confirm licenses, contributor metadata, upload/access status and version-specific persistent identifiers.
