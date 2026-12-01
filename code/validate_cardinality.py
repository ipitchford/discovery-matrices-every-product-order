"""Run the same exact/independent suite against the O(nK) extension."""
import argparse
import hashlib
import json
from pathlib import Path

import validate
from discovery_matrices_cardinality import cardinality_matrix, cardinality_row


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    # Preserve exhaustive_row and the independent subset enumerator.  Only
    # replace the implementation under test with the cardinality method.
    validate.discovery_row = cardinality_row
    validate.discovery_matrix = cardinality_matrix
    result = validate.run(args.quick)
    result["method"] = "cardinality-indexed O(nK) row algorithm"
    result["shared_implementation_sha256"] = result.pop("implementation_sha256")
    result["implementation_sha256"] = hashlib.sha256(
        Path(__file__).with_name("discovery_matrices_cardinality.py").read_bytes()).hexdigest()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
