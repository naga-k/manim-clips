# Manim Clips Workspace

## Project
AI-assisted video clip generation using Manim (Community Edition) with narration via ElevenLabs.

## Structure
- `src/scenes/` — Manim scene files (one per topic)
- `src/audio/<topic>/` — Pre-generated narration per topic
- `media/research/<topic>/` — Paper notes, script drafts, voice samples, BGM
- `media/review/` — Extracted frames for visual review
- `media/output/<topic>/` — Final mixed videos per topic (gitignored under media/)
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

## Audio Workflow (Preferred: VoiceoverScene)
Use `VoiceoverScene` with the custom `ElevenLabsV2Service` for synced narration. This generates audio per-beat and bakes it into the video — no separate mix step, no timing drift.

```python
import sys
sys.path.insert(0, "services")  # adjust to wherever elevenlabs_service.py lives

from manim_voiceover import VoiceoverScene
from elevenlabs_service import ElevenLabsV2Service

class MyScene(VoiceoverScene):
    def setup(self):
        super().setup()
        self.set_speech_service(ElevenLabsV2Service(
            voice_id="VOICE_ID",                # your ElevenLabs voice ID
            model_id="eleven_flash_v2_5",       # cheap/fast
        ))

    def construct(self):
        with self.voiceover("Narration text here.") as tracker:
            self.play(Create(circle), run_time=tracker.duration)
```

**Key notes:**
- `ElevenLabsV2Service` is a custom service that bridges manim-voiceover with ElevenLabs SDK 2.x (the built-in service uses deprecated 0.x API)
- `transcription_model=None` skips Whisper dependency (no word-level bookmarks, but `tracker.duration` works)
- Manim outputs AAC audio by default. VS Code can't play AAC. Re-encode to MP3: `ffmpeg -y -i input.mp4 -c:v copy -c:a libmp3lame -b:a 128k output.mp4`

### Fallback: Separate Mix
For cases where VoiceoverScene doesn't work (e.g., complex multi-track audio, BGM):
1. Generate narration with ElevenLabs TTS
2. Render silent video with plain `Scene`
3. Mix with ffmpeg: `ffmpeg -y -i video.mp4 -i narration.mp3 -i bgm.mp3 -filter_complex "[2:a]volume=0.20[bgm];[1:a][bgm]amix=inputs=2:duration=first[aout]" -map 0:v -map "[aout]" -c:v copy -c:a libmp3lame -b:a 128k final.mp4`

## Content Principles
1. **Understand first.** Trace code, ask questions, understand the math. Understanding IS the content.
2. **No cuts.** Full uncompressed version first. User decides what to cut, not the AI.
3. **Narration + visuals together.** Each beat is one unit. Never script-first or visuals-first.
4. **Full math in storyboard before code.** If it's not in the storyboard, it won't be in the video.
5. **Draft mode first.** gTTS (free) for visual iteration. ElevenLabs only when locked.
6. **Beats have dependencies.** Include prerequisite beats when rendering subsets.

Full workflow, templates, and iteration process in `.agents/skills/manim-clips/SKILL.md`.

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
- Don't overwrite working files — create new ones alongside, let user decide what to keep
- Follow gitignore patterns for output placement (media/ is gitignored)
