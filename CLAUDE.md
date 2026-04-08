# Manim Clips Workspace

## Project
AI-assisted video clip generation using Manim (Community Edition) with narration via ElevenLabs.

## Structure
- `src/scenes/` — Manim scene files (one per topic)
- `src/audio/` — Pre-generated narration audio
- `media/research/` — Paper notes, script drafts, voice samples, BGM
- `media/review/` — Extracted frames for visual review
- `media/` — Manim render output (gitignored)
- `docs/` — Research and best practices
- `.agents/skills/` — Skills (manim-clips, text-to-speech, music)

## Environment
- Python 3.12 with venv at `.venv/`
- Activate: `source .venv/bin/activate`
- Render: `manim render -ql src/scenes/<file>.py <SceneName>`
  - `-ql` = low quality (fast), `-qm` = medium, `-qh` = high, `-qk` = 4K
  - `-s` = last frame only as PNG (fastest layout check)

## AI Tools
- **Claude CLI** — this session IS Claude CLI. Write scenes, render, iterate directly.
- **Claude Agents SDK** — Claude Code wrapper for multi-step workflows.
- **Codex CLI** (`codex exec "prompt"`) — OpenAI subscription, no API key needed.
- **ElevenLabs** — TTS + music via `elevenlabs` SDK (2.42.0+). Env var: `ELEVENLABS_API_KEY`.
- **Gemini** — via `google-genai` SDK (`from google import genai`). Env var: `GEMINI_API_KEY`.
- **AssemblyAI** — Transcription via Python SDK (API key in .env)

Do NOT use Anthropic or OpenAI API keys directly. Use CLI tools that run on subscriptions.

## Audio Workflow
Audio is generated separately and mixed in post. Do NOT use manim-voiceover (incompatible with current ElevenLabs SDK).

1. Generate narration with ElevenLabs TTS (`eleven_v3` model)
2. Generate BGM with ElevenLabs Music API
3. Render silent video with Manim
4. Mix with ffmpeg: `ffmpeg -y -i video.mp4 -i narration.mp3 -i bgm.mp3 -filter_complex "[2:a]volume=0.20[bgm];[1:a][bgm]amix=inputs=2:duration=first[aout]" -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 128k final.mp4`

Use AAC audio (standard for MP4, works on all devices). VS Code webview can't play AAC — use `ffplay` on the dev server to preview.

## Narration Scripts
Use multiple AI models in parallel to draft narration (Claude subagent, `codex exec`, Gemini). Pick/mix best parts. Save in `media/research/<topic>/script-*.md`.

## Skills
Installed via `npx skills add <repo> --skill <name> --yes`. Located in `.agents/skills/`, symlinked to `.claude/skills/`.
- `manim-clips` — scene authoring, layout, audio workflow
- `text-to-speech` — ElevenLabs TTS reference
- `music` — ElevenLabs music generation reference

## Approach
- Explore and iterate hands-on first
- Formalize into repeatable scripts once patterns emerge
- One scene per file in `src/scenes/`
- Descriptive class names: `Clip1_WhatIsAHarness`, `ScaledDotProductAttention`
