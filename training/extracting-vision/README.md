# Extracting Vision (Claude Code skill)

Instead of you explaining everything you want, Claude pulls the plan out of you
with a few rounds of multiple-choice questions, then writes it down in two files:
VISION.md (the plan and every decision) and PROGRESS.md (where you are and what's next).

## Install

1. Unzip this folder.
2. Move the `extracting-vision` folder into your Claude skills folder:
   - Mac / Linux: `~/.claude/skills/`
   - Windows: `C:\Users\<you>\.claude\skills\`
   Or, to use it in one project only, put it in that project's `.claude/skills/`.
3. Start a new Claude Code session.

## Use

Tell Claude "extract my vision", then describe what you want to build, rough is fine.
Answer its questions, and it will turn your answers into the plan.
