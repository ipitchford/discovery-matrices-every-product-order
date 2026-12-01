"""Independent finite checks of the strengthened comparison theorem.

Uses integer elementary coefficients computed by direct subset products,
separately from the discovery-matrix oracle. These checks are not the proof.
Run from any directory; results are written beside the supplied results files.
"""

from itertools import combinations, combinations_with_replacement
from math import comb, prod
from pathlib import Path
import hashlib
import json

def _check(condition, detail=None):
    """Explicit check that stays active under python -O."""
    if not condition:
        raise RuntimeError(f"verification check failed: {detail!r}")



def coefficients(x):
    return tuple(sum(prod(t) for t in combinations(x, k))
                 for k in range(len(x) + 1))


def main():
    alphabet = (0, 1, 2, 4)
    equal_cases = equal_strict = boundary_equal_cases = 0
    for m in range(2, 8):
        vectors = [tuple(reversed(v)) for v in
                   combinations_with_replacement(alphabet, m)]
        coeff = {v: coefficients(v) for v in vectors}
        for x in vectors:
            for y in vectors:
                for h in range(1, m + 1):
                    if y[h - 1] == 0:
                        continue
                    if not (all(y[i] <= x[i] for i in range(h)) and
                            all(y[i] >= x[i] for i in range(h, m))):
                        continue
                    for k in range(1, min(h, m - 1) + 1):
                        equal_cases += 1
                        boundary_equal_cases += int(k == h)
                        cx, cy = coeff[x], coeff[y]
                        if cy[k] >= cx[k]:
                            _check(cy[k + 1] >= cx[k + 1], ((x, y, h, k)))
                        if cy[k] > cx[k]:
                            equal_strict += 1
                            _check(cy[k + 1] > cx[k + 1], ((x, y, h, k)))

    insertion_cases = threshold_cases = 0
    for length in range(3, 9):
        for ascending in combinations_with_replacement(alphabet, length):
            t = tuple(reversed(ascending))
            ct = coefficients(t)
            for a in range(1, length):
                for d in range(1, length - a + 1):
                    s = t[:a] + t[a + d:]
                    m = len(s)
                    cs = coefficients(s)
                    for n in range(2, min(a + 1, m) + 1):
                        insertion_cases += 1
                        threshold_cases += int(a == n - 1)
                        # Compare normalized means by cross multiplication.
                        delta_n = ct[n] * comb(m, n) - cs[n] * comb(length, n)
                        delta_prev = (ct[n - 1] * comb(m, n - 1)
                                      - cs[n - 1] * comb(length, n - 1))
                        if delta_n <= 0:
                            _check(delta_prev <= 0, ((t, a, d, n)))
                        if delta_prev >= 0:
                            _check(delta_n >= 0, ((t, a, d, n)))
                        if delta_prev > 0:
                            _check(delta_n > 0, ((t, a, d, n)))

    sharp = []
    for n in range(3, 13):
        s = (1,) * (n - 2) + (0, 0)
        t = (1,) * (n - 1) + (0, 0)
        _check(coefficients(s)[n] == coefficients(t)[n] == 0)
        _check(coefficients(s)[n - 1] == 0)
        _check(coefficients(t)[n - 1] == 1)
        sharp.append({"n": n, "high_count": n - 2,
                      "positive_lower_mean_numerator": 1,
                      "positive_lower_mean_denominator": comb(n + 1, n - 1)})

    result = {
        "status": "PASS",
        "method": "integer subset products and exact cross multiplication",
        "alphabet": list(alphabet),
        "same_length_vector_lengths": [2, 7],
        "same_length_cases": equal_cases,
        "same_length_strict_premise_cases": equal_strict,
        "same_length_sharp_boundary_cases_k_equals_h": boundary_equal_cases,
        "insertion_total_lengths": [3, 8],
        "insertion_cases": insertion_cases,
        "insertion_sharp_boundary_cases_a_equals_n_minus_one": threshold_cases,
        "sharpness_counterexamples": sharp,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "scope": "finite independent implementation checks; universal proof is in manuscript"
    }
    destination = Path(__file__).resolve().parent.parent / "results" / "crossing_validation.json"
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
