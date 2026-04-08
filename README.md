# manim-clips

AI-assisted video clip generation using [Manim](https://www.manim.community/) (Community Edition) with [ElevenLabs](https://elevenlabs.io/) narration and music.

## Setup

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install manim elevenlabs google-genai python-dotenv
npx skills install  # restore agent skills from skills-lock.json
cp .env.example .env  # add your API keys
```

## Usage

```bash
# Render a scene
manim render -ql src/scenes/meta_harness.py Clip1_WhatIsAHarness

# Generate narration
python3 -c "
from elevenlabs import ElevenLabs
client = ElevenLabs()
audio = client.text_to_speech.convert(text='...', voice_id='...', model_id='eleven_v3')
open('src/audio/clip.mp3','wb').write(b''.join(audio))
"

# Mix video + narration + BGM
ffmpeg -y -i video.mp4 -i narration.mp3 -i bgm.mp3 \
  -filter_complex "[2:a]volume=0.20[bgm];[1:a][bgm]amix=inputs=2:duration=first[aout]" \
  -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 128k final.mp4
```

## Structure

```
src/scenes/          Manim scene files (one per topic)
src/audio/           Pre-generated narration audio
media/research/      Paper notes, script drafts, voice samples
.agents/skills/      Agent skills (manim-clips, text-to-speech, music)
docs/                Research and best practices
```

## Tools

- **Claude CLI** — scene authoring, iteration
- **Codex CLI** — narration script drafting
- **ElevenLabs** — TTS (eleven_v3) + music generation
- **Gemini** — narration script drafting
