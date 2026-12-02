# Review summary (internal, AI-assisted)

This release has had internal AI-assisted review only. It is not peer review, independent external reproduction
or formal verification.

## What was done (2 December 2026)

1. The candidate was prepared by a lead running Codex (model gpt-6-astra). All five cited papers were read in full,
   with an equation-level concordance against Shukla (2021), and the Evidence Press corpus was searched for overlap.
2. A combined five-role review (editor, methodology, domain, perspective, devil's advocate) by one Codex worker. Its
   five perspectives are simulated roles of one model, not five independent reviewers.
3. One revision round with two bounded extensions: an integer-coefficient example attaining 27/13 (Proposition 1)
   and an integer-coefficient realization of the sharp correction infimum (Proposition 2).
4. A targeted Codex re-check of the changed arguments. It found one wording defect in a checker message, which was
   fixed.
5. A cross-model audit by Claude (Anthropic), recorded as AI-assisted adversarial review: it re-derived the
   source-to-potential map with an independent F-term computation, the rank condition on every stratum, the metric
   normalization, the strict correction inequality and the full-gradient cancellation in both examples. It found no
   blocking issue; its requested actions are listed below.
6. The lead then reconstructed the source-term sign algebraically and rebuilt and inspected the final PDF.

No reviewer or model found an error in a theorem. The theorem statements and constants were unchanged by the audit.

## Main objections and how they were resolved

| Objection | Resolution |
|---|---|
| The contribution relative to earlier work (the constant 27/13, field-redefinition transfers, the generic factorization) | HKTT credited for the constant; FPRW for the closest geometric-flux reduction; de Carlos-Guarino-Moreno for fractional-linear changes in a different model; Shukla (4.42) for the generic factorization; Prieto-Quirant-Shukla distinguished as an F-term-ansatz result. The stated contribution is the complete reduction, including zero-entry cases, with the whole real potential transformed |
| Correspondence between the manuscript's potential and the published one | Equation-level concordance with Shukla (3.12), (4.31)-(4.34), (4.39), (4.42), (B.4) |
| Checks based on `assert` would pass vacuously under `python -O` | Every check raises an explicit exception; three altered checkers fail under `-O` |
| Success messages claimed more than the checks test | Messages narrowed; the README separates encoded algebra, source reading and compactification questions |
| The real kinetic metric was only partly displayed | All eight real components displayed in the adopted convention |
| Axion-dressed versus bare flux labels | Dressing explained; no bare support pattern is labelled as Shukla's S8 |
| Is 27/13 sharp, and is the correction threshold attained? | Propositions 1 and 2, with integer coefficients, checked by full-gradient computation; their scope limits stated |
| Source-term sign (Claude audit): the holomorphic K and W of Shukla (4.32) give the opposite sign to the printed (4.31) | The paper adopts the printed sign of (4.31) and says that (4.32) reproduces its magnitude with the opposite sign. "Positive" and "negative" source refer to Eq. (2), not to physical O6/D6 charge assignments. No theorem depends on the sign: Theorem 1 uses only its scaling weight and Theorem 2 treats both signs |
| The abstract opened with specialist terms (Claude audit) | A plain opening sentence on why a positive stationary point matters |
| "Continuous fields" was unclear (Claude audit) | "Real (unquantised) field values" |
| The optimality half of Theorem 2 could be over-read (Claude audit) | The correction class is stated to allow all first jets; the proof says optimality is near-immediate once the limiting fractions are found; a smooth bump extension is noted |
| The test quantity eta depends on the flux point (Claude audit) | Stated where eta is defined |
| Finite covariance examples described too broadly (re-check) | "Eight monomial tensors and one fully nonzero tensor" |

## Limits that remain

The result concerns the specified tree-level eight-field potential. It omits nine blow-up modes, open-string fields
and effects beyond that model. Integer coefficients do not establish every global compactification constraint. The
sharp correction construction prescribes a local function; it does not demonstrate a realizable string correction
or a stable vacuum. The literature search was of limited scope and is not a novelty certificate.
