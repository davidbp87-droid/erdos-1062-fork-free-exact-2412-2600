#!/bin/sh
# Clean-copy check: witness/control/anchor verification (stdlib only).
# Full re-solve (needs OR-Tools):  python3 solve_cpsat.py 2412 600
#                                  python3 solve_highs.py 2412 600
set -e
cd "$(dirname "$0")"
python3 verify.py
