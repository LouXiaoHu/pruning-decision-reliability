# Release status — v1.1.0-rc1

This is a **local release candidate for author review**. It has not been pushed to GitHub as a release, connected to Zenodo, or published. No DOI has been assigned or invented.

## Included scope

- 13 research notebooks under `notebooks/`, including the ViT-Tiny Experiment 16 extension.
- 1 checkpoint-export notebook under `scripts/`.
- Existing Python scripts, figure data, figure PDFs, schemas, environment records and documentation.
- Experiment 17 is excluded because it was not completed and is not used as manuscript evidence.
- The Exp16 notebook's stored outputs and execution counts were cleared to remove run-specific output/path leakage. Every notebook cell and all Python code sources were preserved.

## Checks performed during this packaging step

- All 14 notebooks parse as valid JSON.
- All code cells in the notebooks compile syntactically (without executing experiments).
- Exp16 cell count and all Python code cell sources are identical to the uploaded notebook; only outputs and execution counts were cleared.
- `MANIFEST.csv` and `SHA256SUMS.txt` were regenerated from the candidate tree.
- The release-manifest verification script passes.
- The original figure PDFs and figure-data files are retained.
- The existing research notebooks and scripts are retained; the nested `GitHub_Code_Release_v1.0.0.zip` was removed as a redundant older copy after its `.gitignore` was recovered. No unique experiment notebook or script was present only in that nested ZIP.

## Items requiring author/institution action before public release

1. **License:** `LICENSE_PENDING.md` remains in place. No LICENSE has been selected or added. Obtain written confirmation from the relevant rights holder/institution before choosing terms.
2. **Contributors:** verify the author/contributor names and order in `CITATION.cff`, and confirm institutional permission to publish.
3. **Code review:** review the complete public tree, particularly research notebooks, environment records and checkpoint-export code, for confidential paths, credentials and third-party terms.
4. **Data and checkpoints:** these are not included in this code archive. Publish them separately only after rights and metadata checks.
5. **GitHub:** upload the candidate tree, inspect the public repository, then create a GitHub Release only after approval.
6. **Zenodo:** enable GitHub integration before creating the release. Publish the resulting Zenodo record only after checking title, version, creators, license and files.
7. **DOI:** insert only the DOI actually assigned by Zenodo after publication. No DOI or publication claim is made here.

## Verification limits

This packaging check did not train models, rerun inference, rerun adversarial attacks, verify the original CIFAR split against downloaded raw data, install a fresh GPU environment, or inspect any separately stored model checkpoint. Syntax validation is not experimental reproduction.
