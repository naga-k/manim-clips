---
name: manim-clips
description: Create mathematical and technical animations with Manim Community Edition, with ElevenLabs narration and social media export. Use when the user wants to animate concepts, equations, visualize algorithms, create explainer clips, or produce 3Blue1Brown-style videos. Also use when working with ElevenLabs TTS, background music generation, or exporting for social platforms (X/Twitter, Instagram, YouTube Shorts).
---

## Project Structure

```
src/scenes/<topic>.py    # One scene file per topic
src/audio/               # Pre-generated narration + BGM
media/research/          # Paper notes, script drafts, voice samples
media/review/            # Extracted frames for visual review
media/                   # Manim render output (gitignored)
docs/                    # Research, best practices
```

## Workflow

```
Research → Script → Audio → Code → Render → Mix → Review → Iterate
```

### Phase 1: Research

Gather source material (papers, tweets, repos). Save locally in `media/research/<topic>/`:
- `notes.md` — summarized key concepts
- `paper.pdf` — original paper if available
- Any relevant threads or posts

### Phase 2: Script

Generate narration scripts using multiple AI models in parallel for variety:
- **Claude** (this session) — via subagent
- **Codex** — `codex exec "prompt"`
- **Gemini** — via `google-genai` SDK (`from google import genai`)

Save each draft to `media/research/<topic>/script-<model>.md`. Pick and mix the best parts into `script-final.md`. The narration should flow like someone explaining to a friend — not a corporate paper breakdown, not one-liner mic drops, not AI slop.

### Phase 3: Audio

Generate narration and BGM separately, before writing scene code. See `references/audio.md`.

1. **Voice selection** — generate samples with multiple voices, save to `media/research/<topic>/voice-samples/`, let the user pick
2. **Narration** — generate per-clip audio with chosen voice, save to `src/audio/`
3. **BGM** — generate with ElevenLabs music API, save to `media/research/<topic>/bgm.mp3`
4. **Get durations** — use `ffprobe` to get exact narration durations for timing animations

### Phase 4: Code

Write Manim CE code. Render **silent video** — audio is mixed in post. Use plain `Scene`, not `VoiceoverScene` (manim-voiceover is incompatible with the current ElevenLabs SDK).

See `references/layout.md` for positioning and visual design rules.

#### Scene Structure

```python
from manim import *

config.background_color = BLACK
config.frame_width = 8    # 1:1 for X/Twitter
config.frame_height = 8
config.pixel_width = 1080
config.pixel_height = 1080

CLIP_DURATION = 48.6 + 3  # narration duration + buffer

class Clip1_Title(Scene):
    def construct(self):
        dur = CLIP_DURATION
        # Split duration across sections proportionally
        t1, t2, t3 = dur * 0.35, dur * 0.40, dur * 0.25

        self.next_section("Intro")
        self._intro(t1)

        self.next_section("Main")
        self._main(t2)

        self.next_section("Outro")
        self._outro(t3)

    def _intro(self, dur):
        # ... animations ...
        self.wait(dur - animation_time)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
```

Add a buffer (2-3s) to the audio duration so the video renders slightly longer than needed. ffmpeg trims to match audio in the mix step.

Use `self.next_section("Name", skip_animations=True)` on sections you're not working on for faster dev iteration.

#### Layout Rules (critical)

1. **Always use relative positioning.** `.next_to()`, `.arrange()`, `.to_edge()`. Never `LEFT * 4.5 + UP * 0.5`.
2. **Position groups AFTER arranging.** `arrange()` recenters.
3. **Clean up between sections.** FadeOut everything, don't leave faded objects.
4. **Use `Text()` with `\n` and `line_spacing` for code blocks** — not VGroup of individual Text lines (they overlap).
5. **Simple staggered lists** work better than lists with arrows between items.
6. **Use `Text()` over `Tex()` unless you need LaTeX.**
7. **Avoid** `PURE_RED`, `PURE_GREEN`, `PURE_BLUE` — bleed on compression. Use `_C` variants.

See `references/layout.md` for transforms, timing, rate functions, camera work.

#### Social Media Formats

```python
# X/Twitter (1:1)
config.frame_width = 8
config.frame_height = 8
config.pixel_width = 1080
config.pixel_height = 1080

# YouTube (16:9) — manim default

# Shorts/Reels (9:16)
config.frame_width = 4.5
config.frame_height = 8
config.pixel_width = 1080
config.pixel_height = 1920
```

### Phase 5: Render

```bash
# Dev quality (fast)
manim render -ql src/scenes/<file>.py <SceneName>

# Last frame only (fastest layout check)
manim render -s -ql src/scenes/<file>.py <SceneName>

# Multiple scenes at once
manim render -ql src/scenes/<file>.py Scene1 Scene2 Scene3

# High quality (final)
manim render -qh src/scenes/<file>.py <SceneName>
```

### Phase 6: Mix

Combine silent video + narration + BGM with ffmpeg:

```bash
ffmpeg -y -i video.mp4 -i narration.mp3 -i bgm.mp3 \
  -filter_complex "[2:a]volume=0.20[bgm];[1:a][bgm]amix=inputs=2:duration=first[aout]" \
  -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 128k output_final.mp4
```

This produces one final file with MP3 audio (works in VS Code). No need for separate re-encode step. Adjust BGM volume (0.20 = 20%) as needed.

### Phase 7: Review

Extract frames and review for layout issues:

```bash
# Every 3 seconds
ffmpeg -y -i <video>.mp4 -vf "fps=1/3" media/review/frame_%03d.png

# Specific timestamp
ffmpeg -y -i <video>.mp4 -ss <seconds> -vframes 1 media/review/t<seconds>.png
```

Check for: overlapping elements, off-screen content, ghost objects, empty space, text readability.

The user may provide timestamp-based feedback: "[0:14] the matrices overlap here".

### Phase 8: Iterate

- **Visual changes only** — re-render video, re-mix (audio is unchanged)
- **Narration changes** — regenerate audio with ElevenLabs, update duration constants, re-render + re-mix
- **Layout checks** — use `-s` flag for last-frame PNG before full render

## Common Pitfalls

- After `Transform(A, B)`, scene object is still `A`. After `ReplacementTransform(A, B)`, it's `B`.
- Objects must be added via `self.add()` or animation to be visible.
- `arrange()` recenters — position AFTER arranging.
- `TransformMatchingTex` fails silently on complex formulas — use manual index transforms.
- `DecimalNumber`/`MathTex` in updaters = extremely slow. Use `Text`.
- Updaters on objects added via `LaggedStart` don't work (manim #3950).
- Vary `run_time` — 0.5s snappy, 1-1.5s standard, 2-3s important. Default 1s is monotonous.
- `self.wait(dur - X)` math is fragile — always add a buffer and let ffmpeg handle final length.
