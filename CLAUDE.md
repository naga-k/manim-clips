# Manim Clips Workspace

## Project
AI-assisted video clip generation using Manim (Community Edition) with narration via ElevenLabs and transcription via AssemblyAI.

## Structure
- `src/scenes/` — Manim scene files
- `src/scripts/` — Utility scripts (narration, composition, etc.)
- `src/audio/` — Generated audio files
- `src/output/` — Final rendered clips
- `config/` — Configuration files (styles, etc.) when needed

## Environment
- Python 3.12 with venv at `.venv/`
- Activate: `source .venv/bin/activate`
- Render a scene: `manim render -pql src/scenes/<file>.py <SceneName>`
  - `-ql` = low quality (fast), `-qm` = medium, `-qh` = high, `-qk` = 4K

## AI Tools
- **Claude CLI** — this session IS Claude CLI. Write scenes, render, iterate directly.
- **Claude Agents SDK** — Claude Code wrapper for building multi-step workflows later.
- **Codex CLI** (`codex exec`) — OpenAI subscription, no API key needed.
- **ElevenLabs** — TTS via Python SDK (API key in .env)
- **AssemblyAI** — Transcription via Python SDK (API key in .env)
- **Gemini** — via `google-generativeai` SDK

Do NOT use Anthropic or OpenAI API keys directly. Use CLI tools that run on subscriptions.

## Preview
- VS Code's webview does NOT support AAC audio (Chromium ships without the codec)
- Manim renders MP4 with AAC audio by default → video plays but audio is silent in VS Code
- After rendering, re-encode audio to MP3 for VS Code preview:
  ```
  ffmpeg -i input.mp4 -c:v copy -c:a libmp3lame -q:a 2 output.mp4
  ```
- Or just preview in a regular media player / browser which supports AAC natively

## Approach
- Explore and iterate hands-on first
- Formalize into repeatable scripts once patterns emerge
- One scene per file in `src/scenes/`
- Descriptive class names: `PythagoreanTheorem`, `FourierTransformIntro`
