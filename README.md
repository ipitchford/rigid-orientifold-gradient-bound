# A gradient bound for all Bianchi-compatible fluxes in a rigid type IIA orientifold truncation

Author: **Anonymous**

Version 0.1.0-candidate. DOI [10.5281/zenodo.24763574](https://doi.org/10.5281/zenodo.24763574) (this version); concept DOI [10.5281/zenodo.24763573](https://doi.org/10.5281/zenodo.24763573) (all versions). Source: <https://github.com/ipitchford/rigid-orientifold-gradient-bound>.

A positive stationary point of a scalar potential is necessary for a de Sitter vacuum. This paper studies one particular tree-level potential: the eight real fields in the untwisted sector of Shukla's rigid type IIA orientifold of the six-dimensional torus divided by Z3 × Z3. Earlier tests excluded seven flux classes but left the generic class S8 undecided.

The paper proves that the dimensionless gradient measure obeys **epsilon_V ≥ 27/13 wherever V is positive**, throughout the stated Bianchi-compatible flux class. It therefore excludes positive stationary points of that potential. The constant comes from Hertzberg, Kachru, Taylor and Tegmark. The contribution is the complete reduction of the constrained NS flux tensor and the transformation of the entire real potential, extending earlier field-redefinition arguments to the generic nongeometric case and its degenerate limits.

Two attainability results clarify the scope. An integer-coefficient example attains 27/13, with a positive localized-source term in the minus-sign convention of Eq. (2). For additive corrections, the paper proves a sharp threshold

`c_* = 3 / (37 + 4 sqrt(37)) = 0.04891486439693869...`.

At a corrected positive stationary point, at least one of `|delta V|`, `|X delta V|/9`, or `|Y delta V|/3` must exceed `c_* P`. Here `P` is the sum of the positive NS and RR energies; `X` and `Y` are the flux-dependent vector fields defined in Sections 4–5. This statement uses those specific pointwise tests. It is not a universal percentage bound on the physical size of string corrections. The infimum can be approached using integer coefficients, real (unquantised) field values and a smooth local correction whose value and full first derivative are prescribed.

## Scope and research status

The starting real potential and kinetic conventions are those of [Shukla, Physical Review D 103, 086010 (2021)](https://doi.org/10.1103/PhysRevD.103.086010). The source term follows the minus sign printed in Shukla (4.31); the holomorphic reading of the Kähler potential and superpotential in (4.32) instead gives the opposite sign with the same coefficient dictionary. Source labels here refer to Eq. (2), not physical O6/D6 charge assignments. The manuscript gives the precise equation concordance and five bibliographic references. It does not rederive the compactification in ten dimensions. It omits nine blow-up modes, open-string fields and effects beyond the specified tree-level potential. Integral coefficients do not establish global charge consistency or an exact string duality. The correction construction does not model a string-loop or alpha-prime correction.

This is an unrefereed candidate. Preparation and internal review used AI assistance. The written proofs and symbolic checks are distinct forms of evidence; neither constitutes independent external verification.

## Files and reproduction

| File | Purpose |
|---|---|
| `orientifold.tex`, `robustness.tex`, `orientifold.pdf` | Manuscript source and built paper |
| `verify.py` | Symbolic NS reduction, alternating pairing, covariance, flattening-minor identities, scaling constant and integral normal-form example |
| `verify_robustness.py` | Exact quadratic gap, rational bracket and limiting energy fractions |
| `verify_extensions.py` | Full-gradient equality; integer correction family and affine correction; nine finite rational-point covariance checks |
| `results/*.txt` | Successful optimized-run output, for comparison |
| `requirements.txt` | Exact SymPy dependency version |
| `run_checks.sh`, `build.sh` | Check and PDF build commands |
| `refs.bib` | The five cited works with their DOIs, matching the manuscript bibliography |
| `REVIEW_SUMMARY.md` | Internal AI-assisted review and cross-model audit: objections and how each was resolved |
| `REPLAY_RECEIPT.md`, `ENVIRONMENT.txt` | Release replay record, interpreter and comparison policy |
| `RESEARCH_GATES.json` | Contribution map, sources read, limitation triage |
| `AI_INDEX.md`, `CITATION.cff`, `.zenodo.json`, `MANIFEST.sha256` | Machine-readable guide, citation and archive metadata, file hashes |
| `.github/workflows/replay.yml` | Continuous integration: manifest, the three checks under `-O`, byte comparison with `results/`, negative controls |

Use Python 3.12 with SymPy 1.14.0 installed in the chosen interpreter. The checks have no network dependency, use one process each and run sequentially:

```sh
EP_CHECK_PYTHON=/absolute/path/to/python3 sh run_checks.sh
```

Equivalently, run each checker with that interpreter and `-I -B -O`. Every check raises an explicit exception on failure; optimization does not disable it. The proofs establish the universal statements. The nine rational-point examples consist of eight monomial NS tensors and one fully nonzero tensor and do not exhaust all fluxes or field points. Source-transcription agreement was checked by reading the cited equations; the programs do not parse external papers.

Continuous integration on Linux (Python 3.12, SymPy 1.14.0) reruns the three checks under `-O` in a fresh copy and requires each output to be byte-identical to `results/`; because every printed line is exact, no tolerance is declared. It also requires three deliberately altered checkers to fail. All pass/fail decisions use exact symbolic arithmetic, integer arithmetic or exact rational inequalities. The displayed decimal for `c_*` is informational and is not used in a pass/fail test. No numerical tolerance is needed. Checks were run on CPython 3.12.11 and SymPy 1.14.0. The recorded outputs omit machine timing and paths.

Build the PDF with pdfLaTeX and the standard packages named in the source:

```sh
sh build.sh build
```

The two passes write `build/orientifold.pdf` and build intermediates. PDF timestamps and TeX versions can change the PDF hash without changing its mathematical content. The supplied PDF was built with pdfTeX 1.40.29.

## Licences

Text, LaTeX source and document metadata: **CC0-1.0**. Python and shell code: **MIT**. See `LICENSE-CC0.txt` and `LICENSE-MIT.txt`. Cited third-party works are not included in this package and retain their own rights.
