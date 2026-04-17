# Audio Production Reference

## Architecture

The primary workflow uses `VoiceoverScene` with the custom `ElevenLabsV2Service` (at `services/elevenlabs_service.py`). This bridges manim-voiceover with the current ElevenLabs SDK 2.x, generating TTS per-beat and baking audio directly into the video.

The built-in `ElevenLabsService` from manim-voiceover uses the deprecated 0.x API (`from elevenlabs import generate`) which doesn't exist in SDK 2.x — that's why the custom service exists.

For multi-track audio or BGM mixing, fall back to generating audio separately and mixing with ffmpeg (see "Mixing" below).

## ElevenLabs Setup

Env var: `ELEVENLABS_API_KEY` in `.env`

```python
from elevenlabs import ElevenLabs
import os

client = ElevenLabs(api_key=os.environ.get('ELEVENLABS_API_KEY'))
```

Package: `elevenlabs>=2.0` (current: 2.42.0). Install with `pip install elevenlabs`.

## Standalone Narration Generation

Use this when you need TTS outside of VoiceoverScene (e.g., voice samples, pre-generating audio for review):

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

## Mixing (fallback for multi-track audio)

When VoiceoverScene doesn't fit (e.g., complex BGM mixing), combine silent video + narration + BGM:

```bash
ffmpeg -y -i video.mp4 -i narration.mp3 -i bgm.mp3 \
  -filter_complex "[2:a]volume=0.20[bgm];[1:a][bgm]amix=inputs=2:duration=first[aout]" \
  -map 0:v -map "[aout]" -c:v copy -c:a libmp3lame -b:a 128k final.mp4
```

- BGM volume: 0.20 = 20% (subtle), 0.30 = 30% (noticeable). Default to 20%.
- The video should be slightly longer than the narration (add 2-3s buffer in scene code) so narration doesn't get cut off.

## Gemini SDK Note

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
