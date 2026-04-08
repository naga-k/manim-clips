# Audio Production Reference

## Architecture

Audio is generated separately from video and mixed in post with ffmpeg. Do NOT use manim-voiceover — it's pinned to elevenlabs 0.2.27 and incompatible with the current SDK.

```
Script text → ElevenLabs TTS → narration.mp3
Prompt → ElevenLabs Music → bgm.mp3
Silent manim render → video.mp4

video.mp4 + narration.mp3 + bgm.mp3 → ffmpeg → final.mp4
```

## ElevenLabs Setup

Env var: `ELEVENLABS_API_KEY` in `.env`

```python
from elevenlabs import ElevenLabs
import os

client = ElevenLabs(api_key=os.environ.get('ELEVENLABS_API_KEY'))
```

Package: `elevenlabs>=2.0` (current: 2.42.0). Install with `pip install elevenlabs`.

## Narration Generation

```python
audio = client.text_to_speech.convert(
    text="Narration text here.",
    voice_id="i4Qx0gAaFhoGt4yBvlg8",  # or any voice_id
    model_id="eleven_v3",               # highest quality
    output_format="mp3_44100_128",
)

with open("src/audio/clip1_narration.mp3", "wb") as f:
    for chunk in audio:
        f.write(chunk)
```

### Models
| Model | Languages | Best For |
|---|---|---|
| `eleven_v3` | 70+ | Highest quality, emotional range |
| `eleven_multilingual_v2` | 29 | High quality, long-form |
| `eleven_flash_v2_5` | 32 | Ultra-low latency (~75ms) |

### Voice Selection

List voices:
```python
voices = client.voices.get_all()
for v in voices.voices:
    print(f"{v.voice_id}: {v.name} — {v.labels}")
```

Generate samples with multiple voices to compare, save to `media/research/<topic>/voice-samples/`. Let the user listen and pick.

## BGM Generation

```python
audio = client.music.compose(
    prompt="Soft ambient piano with subtle synth pads, contemplative mood, minimal, not distracting.",
    music_length_ms=60000,
)

with open("media/research/<topic>/bgm.mp3", "wb") as f:
    for chunk in audio:
        f.write(chunk)
```

## Getting Audio Duration

```bash
ffprobe -v error -show_format file.mp3 | grep duration
```

Use this to set `CLIP_DURATION` in the scene file.

## Mixing

Combine silent video + narration + BGM:

```bash
ffmpeg -y -i video.mp4 -i narration.mp3 -i bgm.mp3 \
  -filter_complex "[2:a]volume=0.20[bgm];[1:a][bgm]amix=inputs=2:duration=first[aout]" \
  -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 128k output_final.mp4
```

- BGM volume: 0.20 = 20% (subtle), 0.30 = 30% (noticeable). Default to 20%.
- `-c:a aac` encodes as AAC — standard for MP4, works on all players/devices.
- VS Code webview can't play AAC — use `ffplay` on the dev server to preview.
- Output is one final file. Don't create multiple variants.
- The video should be slightly longer than the narration (add 2-3s buffer in scene code) so the narration never gets cut off.

## Narration Script Writing

Use multiple AI models in parallel to draft narration:
- Claude (subagent) 
- Codex CLI (`codex exec "prompt"`)
- Gemini (`from google import genai`, model `gemini-3.1-pro-preview`)

Pick/mix best parts. Save drafts as `script-<model>.md`, final as `script-final.md`.

Narration should be natural spoken language, not corporate paper summaries or one-liner mic drops.

### Gemini SDK Note

The old `google-generativeai` package is deprecated. Use `google-genai`:

```bash
pip install google-genai
```

```python
from google import genai
import os

client = genai.Client(api_key=os.environ.get('GEMINI_API_KEY'))
response = client.models.generate_content(
    model="gemini-3.1-pro-preview",
    contents="prompt here",
)
print(response.text)
```

Note: `.env` has `GEMINI_API_KEY` but the SDK's auto-detection looks for `GOOGLE_API_KEY`. Pass it explicitly via `Client(api_key=...)`.
