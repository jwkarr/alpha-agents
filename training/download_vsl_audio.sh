#!/bin/bash
# Download all VSL narration audio files from the Alpha Agents course
# Each VSL has a slides.json with an "audio" field pointing to the narration

TRAINING_DIR="/c/Users/justi/Downloads/alpha-agents/training"
BASE_URL="https://alphaagents.ai/vsl"
BLOB_BASE="https://zeig12rsuprvdud0.public.blob.vercel-storage.com"

VSL_PATHS=(
  "v2-open-d"
  "v2-open-g"
  "v2-open-h"
  "v6-open-a"
  "v6-open-b"
  "v6-open-c"
  "prop-lesson-01"
  "prop-lesson-02"
  "prop-lesson-03"
  "prop-lesson-04"
  "prop-lesson-05"
  "prop-lesson-06"
  "prop-lesson-07"
  "prop-lesson-08"
  "prop-lesson-09"
  "prop-lesson-10"
  "where-ideas-come-from"
  "simplicity-wins"
  "audit-mindset"
  "trend-following"
  "breakouts-momentum"
  "sweeping-parameters"
  "walk-forward-testing"
  "correlation-whole-game"
  "correlation-trap"
  "what-diversifies"
  "auditing-portfolio"
)

mkdir -p "$TRAINING_DIR/vsl-audio"
mkdir -p "$TRAINING_DIR/vsl-slides"

for path in "${VSL_PATHS[@]}"; do
  echo "--- $path ---"
  slides_url="${BASE_URL}/${path}/slides.json"

  # Save slides.json
  curl -s "$slides_url" -o "$TRAINING_DIR/vsl-slides/${path}.json"

  # Extract audio URL
  audio_url=$(python3 -c "
import json, sys
try:
    d = json.load(open(sys.argv[1]))
    url = d.get('audio', '')
    if url and not url.startswith('http'):
        # Relative URL - construct full URL
        url = sys.argv[2] + '/' + sys.argv[3] + '/' + url
    print(url)
except Exception as e:
    print('', file=sys.stderr)
    print(str(e), file=sys.stderr)
" "$TRAINING_DIR/vsl-slides/${path}.json" "$BASE_URL" "$path" 2>&1)

  if [ -z "$audio_url" ] || [ "$audio_url" = "" ]; then
    echo "  SKIP: no audio URL found"
    continue
  fi

  # Determine extension
  ext="${audio_url##*.}"
  ext="${ext%%\?*}"  # strip query params
  if [ "$ext" != "mp3" ] && [ "$ext" != "m4a" ] && [ "$ext" != "aac" ]; then
    ext="mp3"
  fi

  outfile="$TRAINING_DIR/vsl-audio/${path}.${ext}"

  if [ -f "$outfile" ]; then
    echo "  EXISTS: $outfile"
    continue
  fi

  echo "  Downloading: $audio_url"
  curl -L -s -o "$outfile" "$audio_url"

  if [ -f "$outfile" ] && [ -s "$outfile" ]; then
    size=$(wc -c < "$outfile")
    echo "  OK: ${size} bytes -> $outfile"
  else
    echo "  FAILED"
    rm -f "$outfile"
  fi
done

echo ""
echo "=== Done ==="
ls -la "$TRAINING_DIR/vsl-audio/"
