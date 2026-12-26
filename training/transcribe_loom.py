"""Transcribe all Loom videos using faster-whisper."""
import os
import sys
from pathlib import Path

os.environ["HF_HUB_OFFLINE"] = "1"

try:
    from faster_whisper import WhisperModel
except ImportError:
    print("ERROR: faster_whisper not found")
    sys.exit(1)

LOOM_DIR = Path(r"C:\Users\justi\Downloads\alpha-agents\training\loom-videos")
OUT_DIR = Path(r"C:\Users\justi\Downloads\alpha-agents\training\loom-transcripts")
OUT_DIR.mkdir(exist_ok=True)

video_files = sorted(LOOM_DIR.glob("*.mp4"))
print(f"Found {len(video_files)} Loom videos to transcribe")
print(f"Output dir: {OUT_DIR}\n")

print("Loading whisper model (base.en)...")
model = WhisperModel("base.en", device="cpu", compute_type="int8")
print("Model loaded.\n")

for i, video_path in enumerate(video_files):
    name = video_path.stem
    out_path = OUT_DIR / f"{name}-transcript.md"

    if out_path.exists() and out_path.stat().st_size > 100:
        print(f"[{i+1}/{len(video_files)}] SKIP (exists): {name}")
        continue

    print(f"[{i+1}/{len(video_files)}] Transcribing: {name}...", end=" ", flush=True)

    try:
        segments, info = model.transcribe(
            str(video_path),
            beam_size=5,
            language="en",
            vad_filter=True,
        )

        lines = []
        lines.append(f"# {name.replace('-', ' ').title()} — Transcript\n")
        lines.append(f"**Source:** `loom-videos/{video_path.name}`")
        lines.append(f"**Duration:** {info.duration:.1f}s ({info.duration/60:.1f} min)")
        lines.append(f"**Language:** {info.language} (prob {info.language_probability:.2f})\n")
        lines.append("---\n")

        full_text = []
        for segment in segments:
            timestamp = f"[{segment.start:.1f}s - {segment.end:.1f}s]"
            text = segment.text.strip()
            full_text.append(text)
            lines.append(f"{timestamp} {text}\n")

        lines.append("\n---\n")
        lines.append("## Clean Transcript\n")
        lines.append(" ".join(full_text))
        lines.append("")

        with open(out_path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

        duration = info.duration
        print(f"OK ({duration/60:.1f}min audio -> {len(full_text)} segments)")

    except Exception as e:
        print(f"FAILED: {e}")

print(f"\nDone! Transcripts in: {OUT_DIR}")
print(f"Files: {len(list(OUT_DIR.glob('*.md')))}")
