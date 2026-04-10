---
name: manim-clips
description: Create mathematical and technical animations with Manim Community Edition, with ElevenLabs narration and social media export. Use when the user wants to create a manim animation, animate concepts, equations, visualize algorithms, create explainer clips, or produce 3Blue1Brown-style videos. Also use when working with ElevenLabs TTS, background music generation, or exporting for social platforms (X/Twitter, Instagram, YouTube Shorts).
---

## Project Structure

```
src/scenes/<topic>.py          # One scene file per topic
src/audio/<topic>/             # Pre-generated narration per topic
media/research/<topic>/        # Paper notes, script drafts, voice samples, BGM
media/review/                  # Extracted frames for visual review
media/output/<topic>/          # Final mixed/re-encoded videos per topic
media/                         # Manim render output (gitignored)
docs/                          # Research, best practices
```

## Workflow

```
Understand → Substance → Storyboard → Code + Audio (VoiceoverScene) → Render → Review → Iterate
```

### Phase 1: Understand

Before making anything, deeply understand the subject matter. Trace code line by line. Ask questions. Build mental models. This is not optional prep — this IS the content creation step. Understanding is the content. Narration and animation are both just delivery.

- Read source code, trace data flows, run queries
- Ask questions until confusion is resolved — each question often becomes a beat or a whole video
- Save notes in `media/research/<topic>/notes.md`
- Gather source material (papers, repos, docs) alongside

### Phase 2: Substance

Capture the understanding as concrete content — the beats, the examples, the gotchas, the real numbers.

- Write down what you learned: specific code paths, edge cases, concrete examples with real numbers
- Let real questions drive the structure — "where does the rank come from?" becomes a section
- Include code line references, table names, formula walkthroughs
- **Don't constrain duration.** Let the content dictate length — duration follows naturally from narration, and cutting content to hit a target length usually weakens the video.
- Save to `media/research/<topic>/content.md`

### Phase 3: Integrated Storyboard

**Design narration and visuals together.** Each beat = narration text + on-screen description as one atomic unit. Never write narration or animation separately — both are delivery, and they must be designed as one.

Save storyboard to `media/research/<topic>/storyboard.md`.

For narration drafting, use multiple AI models in parallel for variety:
- **Claude** (this session) — via subagent
- **Codex** — `codex exec "prompt"`
- **Gemini** — via `google-genai` SDK (`from google import genai`)

The narration should flow like someone explaining to a friend — not a corporate paper breakdown, not one-liner mic drops, not AI slop.
The narration should sound like spoken explanation, not written bullets being read aloud.

#### Narration Rules

- `self.voiceover("...")` text is the literal spoken script. Write it as speech, not slide copy.
- Write narration first, then derive on-screen labels from it. Don't let screen labels dictate the voiceover.
- For internal technical videos, default to the tone of a competent coworker explaining the system to developers and stakeholders.
- Prefer full sentences with connective tissue. Avoid fragment stacks like `"Metric A. Metric B. Metric C."` unless deliberate for emphasis.
- Avoid theatrical transitions such as `"And here is the problem"` or `"This changes everything"` unless the user explicitly wants that tone.
- For each beat, use this structure when possible: `claim -> concrete example -> why it matters -> handoff`.
- If a line sounds like a slide bullet, rewrite it into spoken prose.
- Normalize text for speech before final render — expand abbreviations, units, symbols, dates, etc. into the exact spoken form you want. Don't assume TTS will read shorthand naturally.
- Human-sounding voice models make weak prose more obvious, not less. Raise the writing bar when using premium TTS.
- Read each beat out loud before final render. If it feels choppy or list-like, rewrite before spending credits.

See `references/narration.md` for normalization examples, patterns, and a review checklist.

### Phase 4: Code (with VoiceoverScene)

Use `VoiceoverScene` with the custom `ElevenLabsV2Service` for synced audio. This generates TTS per-beat and bakes audio into the video — no separate mix step, no timing drift.

```python
import sys
sys.path.insert(0, "xq7")  # adjust path to where elevenlabs_service.py lives

from manim import *
from manim_voiceover import VoiceoverScene
from elevenlabs_service import ElevenLabsV2Service

config.background_color = BLACK
config.frame_width = 14.22  # 16:9
config.frame_height = 8
config.pixel_width = 1920
config.pixel_height = 1080

class MyScene(VoiceoverScene):
    def setup(self):
        super().setup()
        self.set_speech_service(ElevenLabsV2Service(
            voice_id="SAz9YHcvj6GT2YYXdXww",  # River
            model_id="eleven_flash_v2_5",       # cheap/fast
        ))

    def construct(self):
        self.next_section("Beat1")
        with self.voiceover("Narration for beat one.") as tracker:
            circle = Circle(color=BLUE_C, fill_opacity=0.3)
            self.play(Create(circle), run_time=tracker.duration)

        self.next_section("Beat2")
        with self.voiceover("Narration for beat two.") as tracker:
            square = Square(color=RED_C, fill_opacity=0.3)
            self.play(Transform(circle, square), run_time=tracker.duration)
```

#### Draft/Final Mode (always use this pattern)

Every scene file should have MODE and BEATS controls at the top:

```python
# ── CONTROLS ──────────────────────────────────────────────
MODE = "draft"          # "draft" = free gTTS, "final" = ElevenLabs
BEATS = None            # list of beat numbers or None for all
# ──────────────────────────────────────────────────────────

if MODE == "final":
    from elevenlabs_service import ElevenLabsV2Service
else:
    from manim_voiceover.services.gtts import GTTSService
```

- `MODE = "draft"` uses `GTTSService(lang="en", tld="com")` — free, no API key, robotic but functional
- `MODE = "final"` uses `ElevenLabsV2Service` — costs ElevenLabs credits
- `BEATS = [5]` renders only beat 5. `BEATS = [5, 8, 9]` renders those three. `BEATS = None` renders all.
- **Never burn ElevenLabs credits on a first render.** Always iterate visuals in draft mode first.
- gTTS quality is fine for checking layout, timing, and pacing.

In `setup()`:
```python
def setup(self):
    super().setup()
    if MODE == "final":
        self.set_speech_service(ElevenLabsV2Service(
            voice_id="SAz9YHcvj6GT2YYXdXww", model_id="eleven_flash_v2_5"))
    else:
        self.set_speech_service(GTTSService(lang="en", tld="com"))
```

In `construct()`:
```python
def _should_render(self, n):
    return BEATS is None or n in BEATS

def construct(self):
    all_beats = [(1, "Beat1", self._beat1), (2, "Beat2", self._beat2), ...]
    for num, section_name, fn in all_beats:
        if self._should_render(num):
            self.next_section(section_name)
            fn()
```

**Key notes on ElevenLabsV2Service:**
- Custom service at `xq7/elevenlabs_service.py` that bridges manim-voiceover with ElevenLabs SDK 2.x
- The built-in `ElevenLabsService` uses deprecated 0.x API (`from elevenlabs import generate`) which doesn't exist in SDK 2.x
- `transcription_model=None` to skip Whisper dependency — no word-level bookmarks, but `tracker.duration` works perfectly for per-beat timing
- Audio is cached — re-renders don't regenerate TTS unless text changes

**Fallback: Separate Mix (for multi-track audio, BGM):**
If VoiceoverScene doesn't fit (e.g., complex BGM mixing), fall back to:
1. Generate narration with ElevenLabs TTS separately
2. Render silent video with plain `Scene`
3. Mix: `ffmpeg -y -i video.mp4 -i narration.mp3 -c:v copy -c:a libmp3lame -b:a 128k output.mp4`
4. With BGM: `ffmpeg -y -i video.mp4 -i narration.mp3 -i bgm.mp3 -filter_complex "[2:a]volume=0.20[bgm];[1:a][bgm]amix=inputs=2:duration=first[aout]" -map 0:v -map "[aout]" -c:v copy -c:a libmp3lame -b:a 128k final.mp4`

See `references/layout.md` for positioning and visual design rules.
See `references/manim-api-animations.md` for the full animations API (Create, Transform, FadeIn, Indicate, LaggedStart, rate functions, etc.).
See `references/manim-api-mobjects.md` for all mobject classes (geometry, text, LaTeX, tables, matrices, graphs, axes, value trackers) and base Mobject methods.
See `references/manim-api-scene.md` for Scene methods, scene types, constants, colors, config, and the complete module index.

#### Layout Rules

Prefer relative positioning, position groups after arranging (since `arrange()` recenters), and clean up between sections. See `references/layout.md` for the full set of positioning, transform, timing, and camera rules.

- For tabular data (e.g., ranked lists with scores), use separate `VGroup` columns arranged independently, then position them side by side — gives clean column alignment vs per-row `arrange(RIGHT)` which misaligns.
- When building multi-part infographics (box + arrow + list), group everything with `VGroup(...).move_to(ORIGIN)` at the end to center the whole composition instead of anchoring one piece and hanging others off it.
- Use the screen — prefer `FONT_MD`/`FONT_LG` sized text centered on screen over tiny text crammed under a parent element. Empty space is wasted space.

#### Social Media Formats

```python
# X/Twitter (1:1)
config.frame_width = 8
config.frame_height = 8
config.pixel_width = 1080
config.pixel_height = 1080

# YouTube (16:9)
config.frame_width = 14.22
config.frame_height = 8
config.pixel_width = 1920
config.pixel_height = 1080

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

### Phase 6: Review

Extract frames and review for layout issues:

```bash
# Every 3 seconds
ffmpeg -y -i <video>.mp4 -vf "fps=1/3" media/review/frame_%03d.png

# Specific timestamp
ffmpeg -y -i <video>.mp4 -ss <seconds> -vframes 1 media/review/t<seconds>.png
```

Check for: overlapping elements, off-screen content, ghost objects, empty space, text readability.

The user may provide timestamp-based feedback: "[0:14] the matrices overlap here".

### Phase 7: Iterate

- **Visual changes only** — re-render (TTS is cached, won't regenerate)
- **Narration changes** — change text in `self.voiceover()`, re-render (new TTS generated automatically)
- **Narration polish** — test spoken flow in `MODE = "draft"` first; switch to `MODE = "final"` only after the script sounds natural when read aloud
- **Layout checks** — use `-s` flag for last-frame PNG before full render
- **Per-beat iteration** — set `BEATS = [5]` and `MODE = "draft"` to iterate one beat for free. When visuals are locked, switch to `MODE = "final"` for that beat only.
- **Render per-beat as separate files** — loop `BEATS = [1]` through `[23]` individually, easier to review than scrubbing one long video
- **Beat dependencies** — beats share state via `self.*` (e.g., `self.opco_boxes` created in beat 1, used in beat 3). When rendering a beat, include all prerequisite beats in the BEATS list or the scene crashes with `AttributeError`.

## Common Pitfalls

- After `Transform(A, B)`, scene object is still `A`. After `ReplacementTransform(A, B)`, it's `B`.
- Objects must be added via `self.add()` or animation to be visible.
- `arrange()` recenters — position AFTER arranging.
- `TransformMatchingTex` fails silently on complex formulas — use manual index transforms.
- `DecimalNumber`/`MathTex` in updaters = extremely slow. Use `Text`.
- Updaters on objects added via `LaggedStart` don't work (manim #3950).
- Vary `run_time` — 0.5s snappy, 1-1.5s standard, 2-3s important. Default 1s is monotonous.
- Don't use `wait_until_bookmark()` without `transcription_model` enabled — it throws. Use `tracker.duration` instead.
- Beat dependencies: `BEATS = [5]` crashes if beat 5 uses `self.project_cards` from beat 2. Include prerequisite beats.
- Manim Sideview (VS Code extension) renders from the file's directory, not the project root. Creates `xq7/media/` cache. Clear it (`rm -rf xq7/media/`) when you get `InvalidDataError` on stale partial movie files.
- **Terminal render + frame extraction:** Claude can render via Bash (`manim render -ql xq7/<file>.py <SceneName>`) and extract frames (`ffmpeg -y -i <video>.mp4 -ss <seconds> -vframes 1 -update 1 /tmp/frame.png`) to visually review the output without the user needing to open the video.
- `Text()` at small font sizes (12-14px) crushes letters together — Pango has no letter spacing control on `Text`. Use `MarkupText` with `<span letter_spacing="600">` instead. Value is Pango units (1024 = 1pt). Don't use `scale_to_fit_width` on text lists — it makes short words huge and long words tiny.
