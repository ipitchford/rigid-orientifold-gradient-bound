# Replay receipt — 0.1.0-candidate

Date: 2 December 2026. Replayed by the Evidence Press publication agent from a fresh copy of the approved candidate,
with the package root as working directory (see `ENVIRONMENT.txt` for the exact command and interpreter).

| Run | Exit | stderr | Output compared with `results/` |
|---|---|---|---|
| `verify.py` under `-O` | 0 | empty | `verify.txt` byte-identical |
| `verify_robustness.py` under `-O` | 0 | empty | `verify_robustness.txt` byte-identical |
| `verify_extensions.py` under `-O` | 0 | empty | `verify_extensions.txt` byte-identical |
| altered `verify.py` (metric length + 1) | 1 | `RuntimeError: Check failed: verify.py:89` | — |
| altered `verify_robustness.py` (gap constant 3 → 4) | 1 | `RuntimeError: Check failed: verify_robustness.py:14` | — |
| altered `verify_extensions.py` (energy 13H/4 → 14H/4) | 1 | `RuntimeError: Check failed: equality total energy` | — |

Interpreter printed inside the run: CPython 3.12.11, SymPy 1.14.0, `sys.flags.optimize` = 1.

Earlier, the candidate's lead ran all three checkers in normal and optimized mode with identical output, and the
same three negative controls under `-O`. After this replay only the title-page DOI line of `orientifold.tex`, the
rebuilt PDF and the release records changed; the checkers, `results/` and `requirements.txt` are byte-identical to
the replayed files. GitHub Actions repeats the checks on Linux on every push (`.github/workflows/replay.yml`).

What the checks establish: exact algebraic identities, the full gradients of the two examples and nine finite
coordinate-covariance examples. The universal statements rest on the written proofs. Source-to-potential
correspondence was checked by reading the cited equations, not by the programs.
