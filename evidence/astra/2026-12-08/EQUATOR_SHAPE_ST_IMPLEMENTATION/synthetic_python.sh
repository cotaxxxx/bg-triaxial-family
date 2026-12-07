#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 -B tests/synthetic_shape_st.py
python3 -B tests/synthetic_stage.py
python3 -B tests/synthetic_schedule.py
python3 -B tests/smoke_e4.py
