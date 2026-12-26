"""Transcribe all VSL audio files using faster-whisper."""
import os
import sys
import glob
from pathlib import Path

# Prevent network calls - model is already cached
os.environ["HF_HUB_OFFLINE"] = "1"

try:
    from faster_whisper import WhisperModel
except ImportError:
    print("ERROR: faster_whisper not found. Install with: pip install faster-whisper")
    sys.exit(1)

AUDIO_DIR = Path(r"C:\Users\justi\Downloads\alpha-agents\training\vsl-audio")
OUT_DIR = Path(r"C:\Users\justi\Downloads\alpha-agents\training\vsl-transcripts")
OUT_DIR.mkdir(exist_ok=True)

# Collect all audio files
audio_files = sorted(
    list(AUDIO_DIR.glob("*.mp3")) + list(AUDIO_DIR.glob("*.m4a")) + list(AUDIO_DIR.glob("*.aac"))
)

print(f"Found {len(audio_files)} audio files to transcribe")
print(f"Output dir: {OUT_DIR}")
print()

# base.en is fast on CPU and accurate for English narration
print("Loading whisper model (base.en)...")
model = WhisperModel("base.en", device="cpu", compute_type="int8")
print("Model loaded.\n")

for i, audio_path in enumerate(audio_files):
    name = audio_path.stem
    out_path = OUT_DIR / f"{name}-transcript.md"

    if out_path.exists() and out_path.stat().st_size > 100:
        print(f"[{i+1}/{len(audio_files)}] SKIP (exists): {name}")
        continue

    print(f"[{i+1}/{len(audio_files)}] Transcribing: {name}...", end=" ", flush=True)

    try:
        segments, info = model.transcribe(
            str(audio_path),
            beam_size=5,
            language="en",
            vad_filter=True,
        )

        # Build transcript
        lines = []
        lines.append(f"# {name.replace('-', ' ').title()} — Transcript\n")
        lines.append(f"**Source:** `vsl-audio/{audio_path.name}`")
        lines.append(f"**Duration:** {info.duration:.1f}s")
        lines.append(f"**Language:** {info.language} (prob {info.language_probability:.2f})\n")
        lines.append("---\n")

        full_text = []
        for segment in segments:
            timestamp = f"[{segment.start:.1f}s - {segment.end:.1f}s]"
            text = segment.text.strip()
            full_text.append(text)
            lines.append(f"{timestamp} {text}\n")

        # Also append a clean version without timestamps
        lines.append("\n---\n")
        lines.append("## Clean Transcript\n")
        lines.append(" ".join(full_text))
        lines.append("")

        with open(out_path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

        duration = info.duration
        print(f"OK ({duration:.0f}s audio -> {len(full_text)} segments)")

    except Exception as e:
        print(f"FAILED: {e}")

print(f"\nDone! Transcripts in: {OUT_DIR}")
print(f"Files: {len(list(OUT_DIR.glob('*.md')))}")
