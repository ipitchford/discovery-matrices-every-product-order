"""Count oracle work and measure illustrative Python runtime.

The cubic baseline counts all core/tail candidates in the triangular matrix:
sum_r r(K-r+1) = K(K+1)(K+2)/6.  It is a count of oracle evaluations, not a
wall-time prediction and not the fastest possible competing implementation.
The arithmetic-mode theorem is separate from the floating-point timings.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path
import platform
import random
import sys
from time import perf_counter

from discovery_matrices import discovery_matrix, discovery_row


def run(sizes, degrees, full=True):
    records = []
    for size in sizes:
        rng = random.Random(20261115 + size)
        e = sorted((10 ** rng.uniform(-1.5, 1.5) for _ in range(size)), reverse=True)
        for n in degrees:
            r = max(1, size // 2)
            start = perf_counter()
            one = discovery_row(e, r, n, mode="float")
            seconds = perf_counter() - start
            records.append({"scope": "one_row", "K": size, "n": n,
                            "r": r, "oracle_evaluations": one.stats.oracle_evaluations,
                            "oracle_requests": one.stats.oracle_requests,
                            "comparisons": one.stats.comparisons,
                            "prefix_updates": one.stats.prefix_updates,
                            "exhaustive_candidates": r * (size - r + 1),
                            "seconds": seconds})
            if full:
                start = perf_counter()
                rows = discovery_matrix(e, n, mode="float")
                seconds = perf_counter() - start
                records.append({"scope": "full_matrix", "K": size, "n": n,
                                "r": None,
                                "oracle_evaluations": sum(x.stats.oracle_evaluations for x in rows),
                                "oracle_requests": sum(x.stats.oracle_requests for x in rows),
                                "comparisons": sum(x.stats.comparisons for x in rows),
                                "prefix_updates": sum(x.stats.prefix_updates for x in rows),
                                "exhaustive_candidates": size * (size + 1) * (size + 2) // 6,
                                "seconds": seconds})
            print(json.dumps(records[-1]), flush=True)
    return {"mode": "float (uncertified)", "python": sys.version,
            "platform": platform.platform(), "degrees": list(degrees),
            "implementation_sha256": hashlib.sha256(
                Path(__file__).with_name("discovery_matrices.py").read_bytes()).hexdigest(),
            "input": "descending 10**Uniform(-1.5,1.5), Random(20261115+K)",
            "timing_replicates": 1,
            "baseline": "all core/tail candidates; not a wall-time comparison",
            "records": records}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--sizes", type=int, nargs="+", default=[64, 128, 256, 512, 1024])
    parser.add_argument("--degrees", type=int, nargs="+", default=[2, 4])
    parser.add_argument("--row-only", action="store_true")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = run(args.sizes, args.degrees, not args.row_only)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    with args.output.with_suffix(".csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=result["records"][0].keys())
        writer.writeheader()
        writer.writerows(result["records"])
