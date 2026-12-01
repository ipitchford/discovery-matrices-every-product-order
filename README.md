# Linear-time discovery-matrix rows for every fixed product order

*A degree-crossing theorem for elementary symmetric means*

Version 0.1.0-candidate, 1 December 2026. DOI [10.5281/zenodo.24727669](https://doi.org/10.5281/zenodo.24727669)
(all versions: [10.5281/zenodo.24727668](https://doi.org/10.5281/zenodo.24727668)). Author: Anonymous.
Release page: https://evidencepress.org/releases/discovery-matrices-every-product-order/

This is a follow-up to the Evidence Press release *Linear-time rows for quadratic e-value discovery matrices*
([10.5281/zenodo.24264048](https://doi.org/10.5281/zenodo.24264048),
https://evidencepress.org/releases/linear-time-discovery-matrices/), which is unchanged.

**Status: unrefereed research candidate.** The results are written proofs, supported by exact computational checks.
They were checked by internal AI-assisted review, proof audits and replays only; see
[REVIEW_SUMMARY.md](REVIEW_SUMMARY.md). This is not peer review, independent reproduction or formal verification.

## What this is about

A study that tests thousands of hypotheses at once (genes, advertising variants, arms of a trial) wants to say how
many of its top findings are real. An *e-value* measures evidence against one hypothesis: when nothing is going on,
its average is at most one, so a large e-value is evidence. Vovk and Wang's *discovery matrix* answers the question
"are more than j of my top r findings real?" for every r and j at once, with a guarantee that holds for all entries
simultaneously, even though the ranking is chosen after seeing the data. Each entry is a minimum, over exponentially
many subsets of hypotheses, of a merged e-value.

**Why products.** When the e-values come from independent or sequential experiments, the average of all products of
n of them (the elementary symmetric mean U_n) is again an e-value, and it rewards many moderate signals much more than
plain averaging. But the best algorithm needed work proportional to K² per row for K hypotheses (K³ for the matrix),
and Vovk and Wang asked in print whether a row can be computed in linear time.

**What was known.** The earlier Evidence Press release answered yes for pairwise products (n = 2) and for mixes of a
constant, the average and U_2. For triple and higher products it only reduced the question to an unproved "chord"
inequality, and only for strictly positive e-values.

**What is new.**

- *Every fixed product order.* One row costs time proportional to nK and the whole matrix nK², for all nonnegative
  e-values, zeros and infinite values included, with no conjecture needed (Theorem 2.2).
- *A degree-crossing theorem* (Theorem 3.2). Slotting values into the middle of a sorted list cannot lower the
  average of n-fold products while raising the average of (n−1)-fold products, as long as at least n−1 values sit
  above the slot. The n−1 is sharp, and the condition can be dropped when U_n of the original list is positive
  (Theorem 3.4).
- *Mixtures.* Mixes of two neighbouring orders, c + λU_{n−1} + μU_n, also work (Theorem 5.1). Some mixes do not: for
  (9U_1 + U_4)/10 the fast search returns an entry that overstates the evidence, about 255 instead of about 248
  (Proposition 5.2), so the method must not be applied blindly to arbitrary mixtures.

**The idea.** To compare a list with a longer list that has extra middle values, differentiate the polynomial whose
roots are the longer list's values. The roots of the derivative form a list of the shorter length with the same
symmetric averages, and it crosses the shorter list only once. A pair-by-pair transfer that keeps one symmetric
polynomial fixed then shows that the next one can only rise. This makes the hidden table of candidates "totally
monotone", which is what the classical SMAWK search needs to find all row minima with linear work.

**Limits.** The chord inequality of the earlier release is still unproved; only the implication it was meant to give
is proved. Which general mixtures work is open. Bounds count arithmetic operations; the exact mode is certified, the
floating-point mode is not. The statistical reading needs independent or sequential e-values and an order and weights
fixed in advance.

**Credit.** The problem and the framework are Vovk and Wang's; SMAWK is due to Aggarwal, Klawe, Moran, Shor and
Wilber; the case n = 2 is the earlier release's.

## Contents

| Path | What it is |
|---|---|
| `manuscript.pdf`, `manuscript.tex` | The paper (16 pages; pdflatex twice) |
| `figures/oracle_evaluations.pdf`, `.png` | Figure 1 (candidate evaluations against K and against n), made by `code/make_figures.py` |
| `code/discovery_matrices.py` | Rectangular method (standard library; exact Fractions or floats) |
| `code/discovery_matrices_cardinality.py` | Total-length method, O(nK) per row (standard library) |
| `code/validate.py`, `code/validate_cardinality.py` | Both implementations against an exhaustive scan (59,880 rows) and a subset enumeration; random and infinite inputs |
| `code/verify_crossing.py`, `code/audit_boundaries.py` | Direct checks of the crossing theorem, its equal-length lemma and the sharpness examples; a separately written audit |
| `code/extensions.py` | Mixtures (Theorem 5.1, Proposition 5.2), the chord-inequality evidence, and the negative controls |
| `code/benchmark.py`, `code/benchmark_cardinality.py` | Evaluation counts for the cost table and Figure 1 |
| `code/run_checks.sh` | Runs every exact check under `python -O` |
| `results/` | Recorded outputs of every script |
| `refs.bib` | Bibliography as BibTeX (from Crossref, DataCite and arXiv records) |
| `AI_INDEX.md`, `PRIOR_ART.md`, `RESEARCH_GATES.json`, `REVIEW_SUMMARY.md`, `REPLAY_RECEIPT.md`, `ENVIRONMENT.txt` | Claim map, prior-art note, prior-art and limitation records, internal review summary, release replay, environment |
| `CITATION.cff`, `.zenodo.json`, `LICENSE.md`, `MANIFEST.sha256` | Citation, deposit metadata, licences, SHA-256 of every file |

## Reproduce

From the package root, with [uv](https://docs.astral.sh/uv/) (or any Python 3.10+; no packages needed for the checks):

```sh
PY="uv run --python 3.12 python3" sh code/run_checks.sh     # about a minute; prints ALL EXACT CHECKS PASSED
uv run --python 3.12 python3 -E -s -B -O code/benchmark.py --output results/benchmark.json              # optional
uv run --python 3.12 python3 -E -s -B -O code/benchmark_cardinality.py --output results/benchmark_cardinality.json
uv run --python 3.12 --with matplotlib==3.10.8 python3 -E -s -B code/make_figures.py                   # figure
```

`run_checks.sh` rewrites the five exact-check outputs in `results/`; they must match the shipped files except for the
`elapsed_seconds` (run time) and `python` (interpreter version) fields. Every check is explicit (no `assert`), so the scripts stay active under `python -O`.
Use `-E -s` rather than `-I`: the scripts import their sibling modules. Benchmark evaluation counts are deterministic;
timings are not compared. GitHub CI reruns the exact checks on every push (blocking) and the benchmarks
(non-blocking).

## Licence and citation

Text, figures, results and records: CC0-1.0. Code: MIT. See [LICENSE.md](LICENSE.md) and [CITATION.cff](CITATION.cff).
Cite as: Anonymous, *Linear-time discovery-matrix rows for every fixed product order*, Evidence Press, version
0.1.0-candidate (2026), https://doi.org/10.5281/zenodo.24727669.
