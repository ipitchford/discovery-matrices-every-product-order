"""Reproducible exact validation; no external dependencies.

Run ``python validate.py`` for the full finite census, independent subset
closure checks, deterministic random cases, and edge cases.  ``--quick`` runs
a smaller census.  JSON output is a transparent record of what was checked.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as F
import hashlib
from itertools import combinations_with_replacement
import json
from math import inf, isclose
from pathlib import Path
import random
import sys
import time

from discovery_matrices import (
    discovery_matrix, discovery_row, exhaustive_row, subset_enumeration_matrix,
)


def _check(condition, detail=None):
    """Explicit check that stays active under python -O."""
    if not condition:
        raise RuntimeError(f"verification check failed: {detail!r}")


def compare_row(e, r, n):
    actual = discovery_row(e, r, n)
    expected = exhaustive_row(e, r, n)
    _check(actual.raw == expected.raw, ((e, r, n, actual, expected)))
    _check(actual.values == expected.values, ((e, r, n, actual, expected)))
    _check(actual.tail_sizes == expected.tail_sizes, ((e, r, n, actual, expected)))
    _check(actual.stats.oracle_evaluations <= r * (len(e) - r + 1))
    return 1


def run(quick=False):
    start = time.perf_counter()
    counts = {"census_rows": 0, "independent_subset_matrices": 0,
              "independent_subset_entries": 0, "random_rows": 0,
              "infinity_rows": 0, "numeric_entries": 0}
    alphabet = [F(0), F(1, 2), F(1), F(2), F(7)]
    for size in range(1, (6 if quick else 9) + 1):
        for values in combinations_with_replacement(alphabet, size):
            e = values[::-1]
            for n in range(1, min(size, 4) + 1):
                for r in range(1, size + 1):
                    counts["census_rows"] += compare_row(e, r, n)
        print(f"Finite census: K={size}, row comparisons={counts['census_rows']}", flush=True)

    # This checks the original closure over all subsets, with independently
    # evaluated combination products, not only a shared core/tail formula.
    subset_alphabet = [F(0), F(1, 2), F(1), F(3)]
    for size in range(1, (4 if quick else 6) + 1):
        for values in combinations_with_replacement(subset_alphabet, size):
            e = values[::-1]
            for n in (1, 2, 3, 4, size + 2):
                actual = discovery_matrix(e, n)
                expected = subset_enumeration_matrix(e, n)
                for a, b in zip(actual, expected):
                    _check(a.raw == b.raw, ((e, n, a, b)))
                    _check(a.values == b.values, ((e, n, a, b)))
                    counts["independent_subset_entries"] += len(a.values)
                counts["independent_subset_matrices"] += 1

    rng = random.Random(907138)
    for _ in range(60 if quick else 600):
        size = rng.randrange(1, 65)
        e = tuple(sorted((F(rng.randrange(0, 500), rng.randrange(1, 21))
                          for _ in range(size)), reverse=True))
        n = rng.choice((1, 2, 3, 4, 7, size, size + 3))
        r = rng.randrange(1, size + 1)
        counts["random_rows"] += compare_row(e, r, n)

    # Exact ties must select the rightmost column, even in all-zero rows.
    for size in range(1, 25):
        for x in (F(0), F(1)):
            for n in (1, 2, 4, size + 1):
                for r in (1, max(1, size // 2), size):
                    result = discovery_row([x] * size, r, n)
                    _check(result.tail_sizes == (size - r,) * r)

    # Eq. (9) is essential when the shorter list uses a lower product order.
    result = discovery_row([F(1, 2), F(1, 2)], 2, 2)
    _check(result.raw == (F(1, 4), F(1, 2)))
    _check(result.values == (F(1, 4), F(1, 4)))

    # The tail objective can fall, rise, and fall; a local stopping rule fails.
    e = (F(10), F(10), F(51, 10), F(51, 10), F(0))
    result = discovery_row(e, r=2, n=2)
    _check(result.raw[0] == F(33001, 1000))
    _check(result.tail_sizes[0] == 3)
    _check(result.raw == exhaustive_row(e, r=2, n=2).raw)

    # Canonical infinity extension is defined before any product arithmetic.
    for e in ((inf,), (inf, 0), (inf, inf, 3, 1, 0),
              (inf, inf, inf), (inf, F(1, 2), F(1, 3), 0)):
        for n in (1, 2, 3, 4, 8):
            actual = discovery_matrix(e, n)
            expected = subset_enumeration_matrix(e, n)
            for a, b in zip(actual, expected):
                _check(a.raw == b.raw and a.values == b.values, ((e, n, a, b)))
                counts["infinity_rows"] += 1

    # Numerical mode is a smoke/sanity check, with benign dynamic ranges.
    # Matching these cases is not a certificate for arbitrary floating input.
    for size in (2, 7, 31, 64):
        e = tuple(sorted((F(rng.randrange(0, 200), 16) for _ in range(size)),
                         reverse=True))
        for n in (2, 3, 4):
            r = max(1, size // 2)
            exact = discovery_row(e, r, n)
            floating = discovery_row(e, r, n, mode="float")
            for x, y in zip(exact.values, floating.values):
                _check(isclose(float(x), y, rel_tol=2e-12, abs_tol=1e-12))
                counts["numeric_entries"] += 1

    for kwargs in ({"values": []}, {"values": [1, 2]}, {"values": [-1]},
                   {"values": [float("nan")]}, {"values": [-inf]},
                   {"values": [1], "n": 0}, {"values": [1], "n": True},
                   {"values": [1], "n": 1.5}, {"values": [1], "r": 0}):
        args = {"values": [1], "r": 1, "n": 2, **kwargs}
        try:
            discovery_row(**args)
        except ValueError:
            pass
        else:
            raise AssertionError(f"invalid input accepted: {args}")
    try:
        discovery_row([1e300, 1e300], 2, 2, mode="float")
    except OverflowError:
        pass
    else:
        raise AssertionError("floating-point coefficient overflow was not detected")

    return {"status": "PASS", "quick": quick, "counts": counts,
            "elapsed_seconds": time.perf_counter() - start,
            "python": sys.version,
            "implementation_sha256": hashlib.sha256(
                Path(__file__).with_name("discovery_matrices.py").read_bytes()).hexdigest(),
            "random_seed": 907138,
            "census_alphabet": [str(x) for x in alphabet],
            "census_max_K": 6 if quick else 9,
            "independent_subset_max_K": 4 if quick else 6,
            "nonunimodal_regression": {"inputs": ["10", "10", "51/10", "51/10", "0"],
                                       "r": 2, "n": 2, "raw_j0": "33001/1000", "tail_size": 3},
            "certification_scope": "Exact rational cases listed; finite computation does not replace the theorem."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = run(args.quick)
    text = json.dumps(result, indent=2) + "\n"
    print(text)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text)
