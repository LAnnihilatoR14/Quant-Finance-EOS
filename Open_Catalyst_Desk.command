#!/bin/bash
set -e
cd "$(dirname "$0")"
if ! command -v python3 >/dev/null 2>&1; then
  echo "Python 3 is required for this local preview. Alternatively publish using GitHub Pages."
  exit 1
fi
python3 -m http.server 8000 --bind 127.0.0.1 &
SERVER_PID=$!
trap 'kill "$SERVER_PID" 2>/dev/null || true' EXIT
sleep 1
if ! kill -0 "$SERVER_PID" 2>/dev/null; then echo "Could not start server. Port 8000 may already be in use."; exit 1; fi
open 'http://localhost:8000/'
echo 'Keep this Terminal window open while viewing the website. Press Control-C to stop.'
wait "$SERVER_PID"
