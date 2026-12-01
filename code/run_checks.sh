#!/bin/sh
# Exact verification suite. Run from the package root: sh code/run_checks.sh
# Every check is explicit (no assert), so -O does not disable anything.
set -e
PY="${PY:-python3}"
FLAGS="-E -s -B -O"
$PY $FLAGS code/validate.py --output results/validation.json > results/validation.stdout
$PY $FLAGS code/validate_cardinality.py --output results/validation_cardinality.json > results/validation_cardinality.stdout
$PY $FLAGS code/verify_crossing.py > results/crossing_validation.json
$PY $FLAGS code/audit_boundaries.py > results/boundary_validation.txt
$PY $FLAGS code/extensions.py --output results/extensions.json > results/extensions.stdout
echo "ALL EXACT CHECKS PASSED"
