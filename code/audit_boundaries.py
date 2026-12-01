"""Independent exact boundary audit; run from any working directory.

This checks the sharpened a >= n-1 crossing theorem and compares selected
implementation outputs with a direct enumeration of the original closure.
The checks supplement the proof; they do not establish it.
"""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from math import comb, inf, prod

from discovery_matrices import discovery_matrix

def _check(condition, detail=None):
    """Explicit check that stays active under python -O."""
    if not condition:
        raise RuntimeError(f"verification check failed: {detail!r}")



def esp(xs):
    coefficients = [1] + [0] * len(xs)
    for size, x in enumerate(xs, 1):
        for degree in range(size, 0, -1):
            coefficients[degree] += x * coefficients[degree - 1]
    return coefficients


def difference_numerator(es, et, m, N, degree):
    return et[degree] * comb(m, degree) - es[degree] * comb(N, degree)


def direct_closure(values, order):
    """No coefficient recurrences, tail reduction, or matrix searching here."""
    size = len(values)
    answer = []
    for r in range(1, size + 1):
        row = []
        for j in range(r):
            best = inf
            for mask in range(1, 1 << size):
                included = sum(bool(mask & (1 << i)) for i in range(r))
                if included < r - j:
                    continue
                xs = [values[i] for i in range(size) if mask & (1 << i)]
                if inf in xs:
                    merged = inf
                else:
                    degree = min(order, len(xs))
                    merged = sum((prod(part) for part in combinations(xs, degree)),
                                 Fraction(0)) / comb(len(xs), degree)
                best = min(best, merged)
            row.append(best)
        answer.append(tuple(row))
    return tuple(answer)


def main():
    crossing_checks = boundary_checks = 0
    for N in range(3, 10):
        for ascending in combinations_with_replacement((0, 1, 2, 4), N):
            t = tuple(reversed(ascending))
            et = esp(t)
            for a in range(1, N):
                for d in range(1, N - a + 1):
                    m = N - d
                    if m < 2:
                        continue
                    s = t[:a] + t[a + d:]
                    es = esp(s)
                    for n in range(2, min(a + 1, m) + 1):
                        lower = difference_numerator(es, et, m, N, n - 1)
                        upper = difference_numerator(es, et, m, N, n)
                        _check(not (upper <= 0 and lower > 0), ((t, a, d, n)))
                        _check(not (lower >= 0 and upper < 0), ((t, a, d, n)))
                        crossing_checks += 1
                        boundary_checks += a == n - 1

    for n in range(3, 10):
        s = (1,) * (n - 2) + (0, 0)
        t = (1,) * (n - 1) + (0, 0)
        _check(esp(s)[n] == esp(t)[n] == 0)
        _check(esp(s)[n - 1] == 0 and esp(t)[n - 1] == 1)

    cases = [
        (Fraction(0),), (Fraction(2),), (Fraction(2), Fraction(0)),
        tuple(map(Fraction, (3, 2, 1, 0, 0))), (Fraction(1, 2),) * 6,
        (Fraction(10), Fraction(10), Fraction(51, 10), Fraction(51, 10), Fraction(0)),
        (inf, Fraction(2), Fraction(0)),
        (inf, inf, Fraction(1, 3), Fraction(0)), (inf,) * 5,
    ]
    code_checks = 0
    for values in cases:
        size = len(values)
        for n in sorted(set((1, 2, size, size + 1, 1000000))):
            actual = tuple(row.values for row in discovery_matrix(values, n))
            _check(actual == direct_closure(values, n), ((values, n)))
            code_checks += 1

    for alpha in (Fraction(1, 2), Fraction(1, 4)):
        threshold = 1 / alpha
        row = discovery_matrix((threshold,), 1)[0].values + (Fraction(1),)
        lower_bound = next(j for j, value in enumerate(row) if value < threshold)
        _check(lower_bound == 1)

    print({
        "crossing_exact_checks": crossing_checks,
        "sharp_boundary_a_n_minus_1": boundary_checks,
        "sharp_counterfamilies_checked": 7,
        "direct_closure_matrix_checks": code_checks,
        "threshold_equality_checks": 2,
        "failures": 0,
    })


if __name__ == "__main__":
    main()
