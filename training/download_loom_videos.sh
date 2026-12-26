#!/bin/bash
# Download all 28 Loom videos from the Alpha Agents course using yt-dlp
# Maps Loom IDs to descriptive filenames

TRAINING_DIR="/c/Users/justi/Downloads/alpha-agents/training/loom-videos"
mkdir -p "$TRAINING_DIR"

declare -A VIDEOS
VIDEOS["4f16a13bdd604164bb28406eaf12c5a5"]="welcome-to-ai-trading-floor"
VIDEOS["06df521e4a9b43ca9ef32ff0605b0cf5"]="creating-profitable-strategies"
VIDEOS["ab9c1f598fac4814a9cd974727b4c461"]="set-up-your-ai-trading-floor"
VIDEOS["4a3256639c6c4a628de845a9d0f3f0d5"]="build-uncorrelated-portfolio"
VIDEOS["fecd4e51c0c64e678cffd818f1a4ce91"]="turn-video-into-strategy"
VIDEOS["37bb446798d541e1a9ac088eb49bb8e4"]="hunt-for-edges-autonomously"
VIDEOS["756d76c346294405a10736877ced1c55"]="backtesting-intraday-futures"
VIDEOS["694529d12a6a4c96874d02cdc449801c"]="how-to-build-ai-trading-agents"
VIDEOS["9026c1e3d21546d3915a42d975de737c"]="watch-three-agents-find-trades"
VIDEOS["eb672edf37294eeb9c805291e61f3426"]="how-to-prove-agent-works"
VIDEOS["b023077c09314f1193d1031e0a6baa59"]="build-uncorrelated-trading-agents"
VIDEOS["901b06fdeb8d46b085ee1d107fffdbc9"]="be-your-own-fund-manager"
VIDEOS["28dcdf9122fc4847a1765c055c56baba"]="which-trade-to-take-first"
VIDEOS["74a1c8b564e34a0a879eada4acf0ca24"]="agentic-trading-example"
VIDEOS["a9dc5d16d872444f8b42ddd799052c75"]="mnq-ema-pullback-losing-to-edge"
VIDEOS["f6c58eb986c04dcab0d191674d056efa"]="4000-trades-to-354-that-matter"
VIDEOS["dd929fb96f024baf901d1f0f9fb30fab"]="same-indicator-brand-new-edge"
VIDEOS["3ec5954667714e82a409e62d7b5f0d4b"]="dark-pools-piggyback-trades"
VIDEOS["5b68e3e022bc40a5818592baa323a83b"]="beat-the-rulebook-prop-firms"
VIDEOS["5d090a307a934db9a98c9c44042c7070"]="build-trading-copilot"
VIDEOS["de86eda524d74d36adda357bd4878f23"]="ai-breakout-trader"
VIDEOS["3e1e71a5eb98480f8b1631ccf9da0401"]="your-own-etf-agent"
VIDEOS["357b3967f3854e27ac57268406794a60"]="how-to-automate-trading"
VIDEOS["7bf2b2296f7e4621b8a1415a1bcc19f2"]="automate-trade-using-claude-code"
VIDEOS["906b7d43ff974359a4b9636da74b8495"]="connect-broker-with-claude-code"
VIDEOS["39b56e198a304f4c871e37bae1186cc7"]="mean-reversion-explained"
VIDEOS["d2ec7584c2dc4f3991ff567fdaa0be76"]="claude-code-for-beginners"
VIDEOS["e667683feeb44387b30118e3723540b9"]="install-claude-code"

count=0
total=${#VIDEOS[@]}

for loom_id in "${!VIDEOS[@]}"; do
  name="${VIDEOS[$loom_id]}"
  count=$((count + 1))
  outfile="$TRAINING_DIR/${name}.mp4"

  if [ -f "$outfile" ]; then
    echo "[$count/$total] EXISTS: $name"
    continue
  fi

  echo "[$count/$total] Downloading: $name ($loom_id)"
  yt-dlp -f "bestvideo+bestaudio/best" \
    --merge-output-format mp4 \
    -o "$outfile" \
    "https://www.loom.com/share/${loom_id}" 2>&1 | tail -3

  if [ -f "$outfile" ]; then
    size=$(du -h "$outfile" | cut -f1)
    echo "  OK: $size"
  else
    echo "  FAILED"
  fi
done

echo ""
echo "=== Done: $count videos ==="
ls -lh "$TRAINING_DIR/"
