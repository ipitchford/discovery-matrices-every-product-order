"""Record the O(nK) extension with the same inputs and counters as the baseline."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

import benchmark
from discovery_matrices_cardinality import cardinality_matrix, cardinality_row


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--sizes", type=int, nargs="+", default=[64, 128, 256, 512, 1024])
    parser.add_argument("--degrees", type=int, nargs="+", default=[2, 4])
    parser.add_argument("--row-only", action="store_true")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    benchmark.discovery_row = cardinality_row
    benchmark.discovery_matrix = cardinality_matrix
    result = benchmark.run(args.sizes, args.degrees, not args.row_only)
    result["method"] = "cardinality-indexed O(nK) row algorithm"
    result["shared_implementation_sha256"] = result.pop("implementation_sha256")
    result["implementation_sha256"] = hashlib.sha256(
        Path(__file__).with_name("discovery_matrices_cardinality.py").read_bytes()).hexdigest()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    with args.output.with_suffix(".csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=result["records"][0].keys())
        writer.writeheader()
        writer.writerows(result["records"])
