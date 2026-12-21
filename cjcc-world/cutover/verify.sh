#!/usr/bin/env bash
# CJCC WORLD - verify the running stack and write evidence.
set -euo pipefail
B="${CJCC_API:-http://127.0.0.1:8000/api}"
OUT="${1:-cutover-verify.txt}"
{
  echo "=== verify $(date -u +%FT%TZ) ==="
  echo "-- health --";      curl -fs "$B/health"; echo
  echo "-- offices --";     curl -fs "$B/offices" | tr ',' '\n' | grep -E '"id"' || true
  for d in executive operations markets comms governance commerce benefits concierge creative penthouse; do
    code=$(curl -s -o /dev/null -w '%{http_code}' "$B/offices/$d")
    echo "office $d -> HTTP $code"
  done
  echo "-- FIRE must be submitted:false --"; curl -fs -X POST "$B/signals/1/fire"; echo
  echo "-- vault has no secrets --"; curl -fs "$B/vault" | grep -o '"has_secret":[01]' | sort -u
} | tee "$OUT"
echo "evidence written to $OUT"
