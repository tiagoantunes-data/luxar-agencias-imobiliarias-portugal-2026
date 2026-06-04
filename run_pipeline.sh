#!/usr/bin/env bash
# Pipeline completo: raw -> processed -> gráficos.
set -euo pipefail
cd "$(dirname "$0")"

python3 src/build_dataset.py
python3 src/make_charts.py

echo "Concluído. Gráficos em outputs/graficos/"
