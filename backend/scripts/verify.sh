#!/usr/bin/env bash
set -euo pipefail

python3 -m compileall app
python3 -m unittest discover app/tests
