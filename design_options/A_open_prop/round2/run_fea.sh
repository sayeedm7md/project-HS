#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 CCX_NPROC_RESULTS=1 CCX_NPROC_EQUATION_SOLVER=1 PYTHONDONTWRITEBYTECODE=1
mkdir -p "$PWD/fea_output/tmp"
export TMPDIR="$PWD/fea_output/tmp"
if command -v ccx >/dev/null && python3 -B -c 'import gmsh,numpy' 2>/dev/null; then
  exec python3 -B fea_A2.py
fi
export MAMBA_ROOT_PREFIX="${MAMBA_ROOT_PREFIX:-$HOME/mm/root}"
exec "${MAMBA_EXE:-$HOME/mm/micromamba}" run -n fea python -B fea_A2.py
