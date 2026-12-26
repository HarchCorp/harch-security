#!/bin/bash
# C2 VLM helper: bash c2_vlm.sh <label> <image> <prompt-file> — retries on 429.
LABEL="$1"; IMG="$2"; PF="$3"
OUT="/tmp/C2-vlm-$LABEL.json"
for i in 1 2 3 4 5; do
  z-ai vision -p "$(cat "$PF")" -i "$IMG" -o "$OUT" > /dev/null 2>&1
  if [ -s "$OUT" ]; then
    python3 -c "import json;print(json.load(open('$OUT'))['choices'][0]['message']['content'])"
    exit 0
  fi
  echo "[retry $i] $LABEL rate-limited, waiting 30s..." >&2
  sleep 30
done
echo "VLM FAILED for $LABEL" >&2
exit 1