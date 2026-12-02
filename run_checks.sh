#!/bin/sh
set -eu
cd "$(dirname "$0")"
EP_CHECK_PYTHON=${EP_CHECK_PYTHON:-python3}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
"$EP_CHECK_PYTHON" -I -B -O verify.py
"$EP_CHECK_PYTHON" -I -B -O verify_robustness.py
"$EP_CHECK_PYTHON" -I -B -O verify_extensions.py
