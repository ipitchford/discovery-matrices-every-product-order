# Replay receipt (v0.1.0-candidate)

Release replay, 1 December 2026, macOS arm64, fresh copy of the approved candidate, cwd = package root, command as in
README.md (`PY="uv run --python 3.12 python3" sh code/run_checks.sh`, flags -E -s -B -O). Interpreter recorded inside
the run: CPython 3.14.7 (the `uv run --python 3.12` request resolved through a local shim); see ENVIRONMENT.txt.

| Run | Exit | Output vs shipped |
|---|---|---|
| run_checks.sh (validate, validate_cardinality, verify_crossing, audit_boundaries, extensions under -O) | 0 | ALL EXACT CHECKS PASSED; crossing_validation.json, boundary_validation.txt and extensions.stdout byte-identical; validation*.json/.stdout and extensions.json identical except elapsed_seconds; negative controls (leftmost-tie SMAWK mutant 1,379 of 3,012 rows; chord control 611 of 5,907) reproduced |
| validate.py without -O | 0 | identical except elapsed_seconds |

Benchmarks were not rerun by the publisher (their evaluation counts were rerun and found identical by the internal
review); GitHub CI reruns them as a non-blocking job. After the replay only the DOI line on the title page of
manuscript.tex was added, the PDF was rebuilt (pdflatex twice; 16 pages as before; text differs only by the DOI line)
and release records were written. Code, figures and results are byte-identical to the replayed candidate. GitHub CI
(Linux) reruns every exact check on every push.
