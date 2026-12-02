# Guide to the research package

Author: Anonymous. Version 0.1.0-candidate. DOI 10.5281/zenodo.24763574 (concept DOI 10.5281/zenodo.24763573).

Read [README.md](README.md) for the problem, result and limitations. Read
[orientifold.pdf](orientifold.pdf) for the proofs; its editable source is
[orientifold.tex](orientifold.tex) with [robustness.tex](robustness.tex).

## Claims

- Theorem 1: universal gradient bound epsilon_V >= 27/13 for the specified real potential on the whole Bianchi locus, including the generic class S8.
- Lemma 1: factorization of every compatible NS flux tensor, including zero components.
- Proposition 1: exact attainment of 27/13 in the unrestricted integer coefficient class (positive source term in the convention of Eq. (2)).
- Theorem 2: strict correction threshold c_* = 3/(37 + 4 sqrt(37)) in the three stated pointwise tests.
- Proposition 2: integer coefficients realizing the correction infimum.

## Evidence

- [verify.py](verify.py), [verify_robustness.py](verify_robustness.py) and
  [verify_extensions.py](verify_extensions.py) check algebraic identities and examples exactly;
  their saved outputs are [results/verify.txt](results/verify.txt),
  [results/verify_robustness.txt](results/verify_robustness.txt) and
  [results/verify_extensions.txt](results/verify_extensions.txt). Run them with [run_checks.sh](run_checks.sh).
- [REPLAY_RECEIPT.md](REPLAY_RECEIPT.md) and [ENVIRONMENT.txt](ENVIRONMENT.txt): release replay, interpreter, negative controls.
- [REVIEW_SUMMARY.md](REVIEW_SUMMARY.md): internal AI-assisted review, cross-model audit and dispositions.
- [RESEARCH_GATES.json](RESEARCH_GATES.json): contribution map, sources read and limitation triage.
- [refs.bib](refs.bib): the five cited works. [MANIFEST.sha256](MANIFEST.sha256): file hashes.

## Trust boundary

The universal statements rest on the written proofs. The scripts do not certify ten-dimensional
consistency, microscopic corrections, global charge constraints or completeness of a literature
search. This is an unrefereed candidate prepared and internally reviewed with AI assistance; no
external peer review or independent external verification is claimed.

Licences: text CC0-1.0 ([LICENSE-CC0.txt](LICENSE-CC0.txt)); code MIT ([LICENSE-MIT.txt](LICENSE-MIT.txt)).
