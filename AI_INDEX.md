# AI index: Linear-time discovery-matrix rows for every fixed product order (v0.1.0-candidate)

Machine-oriented map of claims, evidence and limits. Human readers should start with [README.md](README.md) ("What
this is about") and the paper [manuscript.pdf](manuscript.pdf) (source [manuscript.tex](manuscript.tex); Section 1
gives the problem, what was known, what is new and a roadmap; Section 6 the relation to the earlier release; Section 9
related work, limits and open questions; the AI-use statement precedes the appendix).
DOI 10.5281/zenodo.24727669 (concept 10.5281/zenodo.24727668). Follow-up to 10.5281/zenodo.24264048 (EP2026).
Status: unrefereed candidate; internal AI-assisted review, proof audits and exact computation only.

## Notation

K e-values sorted e_1 ≥ … ≥ e_K ≥ 0. σ_j: elementary symmetric polynomial; U_j = σ_j / C(m, j): elementary
symmetric mean of a list of length m. F_n: U_n for lists of length ≥ n, the plain product for shorter lists, +∞ if any
entry is +∞. D_{r,j}: Vovk-Wang discovery matrix entry (minimum of F_n over index sets I with at most j of the top r
outside I). Separated lists A ≥ C ≥ B, S = A ⊎ B, T = A ⊎ C ⊎ B, a = |A|. Total monotonicity: the property of a
candidate array that lets SMAWK find all row minima with a linear number of evaluations.

## Claims and where they are proved

| ID | Claim | Location | Status / dependence |
|---|---|---|---|
| REDUCE | Each row reduces to a two-parameter core-and-tail search (Vovk-Wang; EP2026 Prop. 3.1) | Proposition 2.1 | cited, recapped |
| MAIN | For every n ≥ 1 one row of the U_n discovery matrix costs O(nK) arithmetic operations (raw and regularised) and the matrix O(nK²); zeros and +∞ allowed | Theorem 2.2, Section 4.4 | written proof from CROSS, TM, TM-CARD |
| CROSS | If a ≥ n−1 and abs(S) ≥ n: U_n(T) ≤ U_n(S) ⇒ U_{n−1}(T) ≤ U_{n−1}(S); and U_{n−1}(T) ≥ U_{n−1}(S) ⇒ U_n(T) ≥ U_n(S) | Theorem 3.2 (with Lemma 3.3, interlacing by Rolle) | written proof; `verify_crossing.py`, `audit_boundaries.py` |
| CROSS-POS | The size condition can be dropped when U_n(S) > 0 (in particular for strictly positive lists) | Theorem 3.4 | written proof; 20,000 exact random cases (`extensions.py`) |
| SHARP | The threshold n−1 is sharp: explicit family with a = n−2 | Remark 3.5 | written proof; checked for n = 3..12 |
| WEAK | Weak crossing without a size condition | Lemma 3.6 | written proof |
| TM | Tail-indexed candidate columns are totally monotone for core sizes a ≥ n | Theorem 4.1 | written proof |
| TM-CARD | Total-length columns are totally monotone for all core sizes; sentinel completion | Theorem 4.2, Lemma 4.3 | written proof |
| ADJ | Every mixture c + λU_{n−1} + μU_n (c, λ, μ ≥ 0) has totally monotone arrays and O(K) rows for fixed n | Theorem 5.1 | written proof; 757,898 comparisons and 24,864 entries against subset enumeration |
| COUNTER | For (9U_1 + U_4)/10 the array is not totally monotone and SMAWK returns D_{5,0} = 918581/3600 (≈ 255.2) instead of 346931/1400 (≈ 247.8); also with positive perturbations and small intermediate weights | Proposition 5.2 | exact (`extensions.py`) |
| CHORD | The chord inequality (EP2026 Conjecture 8.1) remains open; its intended consequence (EP2026 Prop. 8.2 conclusion, hence EP2026 Thm 8.3) now holds unconditionally; single crossing alone does not give the inequality | Section 6 | written argument plus exact example; 5,907 configurations evidence only |
| VALID | The computed matrix equals the Vovk-Wang subset-closure definition, so the statistical guarantee is unchanged | Section 7 | written proof; 1,045 matrices (15,540 entries) against subset enumeration |
| COST | Cost table at K = 1,024; at n = 64 one row needs 34,187 (rectangular) versus 4,986 (total-length) evaluations | Section 8, Figure 1 | measured counts (`benchmark*.py`); timings not claims |

## Evidence

- [code/validate.py](code/validate.py) → [results/validation.json](results/validation.json): rectangular method against the exhaustive scan (59,880 rows), subset enumeration, random and infinite inputs.
- [code/validate_cardinality.py](code/validate_cardinality.py) → [results/validation_cardinality.json](results/validation_cardinality.json): total-length method, same checks.
- [code/verify_crossing.py](code/verify_crossing.py) → [results/crossing_validation.json](results/crossing_validation.json): 61,876 equal-length and 22,406 insertion cases; SHARP.
- [code/audit_boundaries.py](code/audit_boundaries.py) → [results/boundary_validation.txt](results/boundary_validation.txt): 47,046 further insertion cases, 40 matrices against an independent subset closure.
- [code/extensions.py](code/extensions.py) → [results/extensions.json](results/extensions.json): CROSS-POS regime, ADJ, COUNTER, gap-2 evidence (156,729 comparisons, not proof), CHORD evidence; negative controls (leftmost-tie SMAWK mutant disagrees on 1,379 of 3,012 rows; chord control negative on 611 of 5,907).
- [code/benchmark.py](code/benchmark.py), [code/benchmark_cardinality.py](code/benchmark_cardinality.py) → results/benchmark*.csv/json: COST.
- [REPLAY_RECEIPT.md](REPLAY_RECEIPT.md), [ENVIRONMENT.txt](ENVIRONMENT.txt): release replay; [REVIEW_SUMMARY.md](REVIEW_SUMMARY.md): internal review; [PRIOR_ART.md](PRIOR_ART.md) and [RESEARCH_GATES.json](RESEARCH_GATES.json): prior art and limitation records; [refs.bib](refs.bib): bibliography.

## Limits

- Covers pure U_n for every fixed n and adjacent-order mixtures; general mixtures can fail (COUNTER); gap-2 mixtures are open.
- The chord inequality of EP2026 is not proved.
- Bounds count arithmetic operations, not bit operations; the floating-point mode is not certified.
- The statistical reading needs independent or sequential e-values and an order and weights fixed in advance.
- Literature search of limited scope. No human referee, independent reproduction or proof-assistant formalisation.

## Replay and records

Commands in [README.md](README.md). CI: [.github/workflows/replay.yml](.github/workflows/replay.yml). Hashes: [MANIFEST.sha256](MANIFEST.sha256). Licences: [LICENSE.md](LICENSE.md); citation: [CITATION.cff](CITATION.cff).
