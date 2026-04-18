#!/bin/sh
set -e
cd /app
if [ ! -f node_modules/.bin/next ]; then
  echo "[langry-frontend] Installing dependencies (first run or empty node_modules volume)..."
  npm install
fi
exec npm run dev -- --hostname 0.0.0.0 --port "${PORT:-3000}"
