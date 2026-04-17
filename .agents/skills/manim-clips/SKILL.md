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
Understand → Substance → Storyboard → Code + Audio (VoiceoverScene) → Render → Review → Iterate → Share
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
- Normalize text for speech before final render. Write numbers as digits (`"0.005"`, `"$10M"`) not spelled out (`"zero point zero zero five"`). ElevenLabs reads numbers well — spelling them out sounds robotic. Expand abbreviations and symbols only when the spoken form differs from the written form.
- Human-sounding voice models make weak prose more obvious, not less. Raise the writing bar when using premium TTS.
- Read each beat out loud before final render. If it feels choppy or list-like, rewrite before spending credits.

See `references/narration.md` for normalization examples, patterns, and a review checklist.

### Phase 4: Code (with VoiceoverScene)

Use `VoiceoverScene` with the custom `ElevenLabsV2Service` for synced audio. This generates TTS per-beat and bakes audio into the video — no separate mix step, no timing drift.

```python
import sys
sys.path.insert(0, "services")  # adjust path to where elevenlabs_service.py lives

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
            voice_id="VOICE_ID",                # your ElevenLabs voice ID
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
            voice_id="VOICE_ID", model_id="eleven_flash_v2_5"))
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

#### Split Voiceover Pattern

For tight animation sync, break narration into multiple `self.voiceover()` calls instead of one big block. Each voiceover controls its own animations:

```python
# BAD: one big voiceover, animations play sequentially with no sync
with self.voiceover("First we set up the axes. Then we plot the curve. Then we highlight the peak.") as tracker:
    self.play(Create(axes), run_time=0.5)
    self.play(Create(curve), run_time=0.5)
    self.play(Indicate(peak), run_time=0.5)

# GOOD: each sentence syncs to its own animation
with self.voiceover("First we set up the axes.") as tracker:
    self.play(Create(axes), run_time=min(0.8, tracker.duration * 0.5))

with self.voiceover("Then we plot the curve.") as tracker:
    self.play(Create(curve), run_time=min(0.8, tracker.duration * 0.5))
```

Keep calculations on screen through their voiceover — fade only after the voiceover ends, not during it. The viewer needs time to read the formula while hearing the explanation.

#### MathTex for Formulas

Use `MathTex` with `Write` animation for formula reveals. For a formula that should start large (readable) then shrink to a reference position:

```python
formula = MathTex(r"e^{i\pi} + 1 = 0", font_size=36)
formula.move_to(ORIGIN)  # start centered
formula_target = formula.copy().scale(0.55).next_to(title, DOWN, buff=0.15)

self.play(Write(formula), run_time=0.8)  # write at full size
# later, shrink to reference position as other elements appear
self.play(formula.animate.become(formula_target), run_time=0.6)
```

Escape `&` as `&amp;` in MarkupText (e.g., `A&amp;B`). MathTex handles `&` natively.

#### Animation Selection

Use the right animation for the content — not `FadeIn` for everything:
- `Write` — formulas, equations, text that should look "written"
- `Create` — geometric objects, axes, curves
- `GrowFromCenter` — dots, badges, small elements appearing
- `GrowArrow` — arrows connecting elements
- `Indicate` — pulsing highlight on an existing element
- `ReplacementTransform` — morphing one element into another

**Key notes on ElevenLabsV2Service:**
- Custom service at `services/elevenlabs_service.py` (or wherever it lives in your project) that bridges manim-voiceover with ElevenLabs SDK 2.x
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

**Iteration order** — follow this sequence, don't skip ahead:
1. **Content accuracy** — verify claims against the source codebase before touching visuals
2. **Plan the visual** — describe and confirm the visual design before writing code
3. **Build full beat** — get the overall layout and flow working as one unit
4. **Break down line by line** — split voiceovers, sync each animation to its narration

**WIP workflow** — for fast iteration on individual beats:
1. Set `BEATS = [N]` in the scene file
2. Render to a fixed WIP file: `manim render -ql file.py ClassName -o .../media/videos/wip.mp4`
3. Refresh the board in the browser — the WIP video auto-updates, no HTML rebuild needed
4. When done, set `BEATS = None` and render the full video

**Other iteration patterns:**
- **Visual changes only** — re-render (TTS is cached, won't regenerate)
- **Narration changes** — change text in `self.voiceover()`, re-render (new TTS generated automatically)
- **Narration polish** — test spoken flow in `MODE = "draft"` first; switch to `MODE = "final"` only after the script sounds natural when read aloud
- **Layout checks** — use `-s` flag for last-frame PNG before full render
- **Beat dependencies** — beats share state via `self.*` (e.g., `self.axes` created in beat 1, used in beat 3). When rendering a beat, include all prerequisite beats in the BEATS list or the scene crashes with `AttributeError`.

### Phase 8: Share

After iterating, distribute the rendered videos to stakeholders. Two sharing patterns:

#### Local HTML preview (for iteration)

Generate a single HTML file with `<video>` tags pointing to local `.mp4` renders. Open in browser to check content, layout, and descriptions before pushing anywhere.

- Use relative paths from the HTML file to the video files
- Open with `open -a 'Google Chrome' <file>.html` (bare `open` may default to a text editor on macOS)
- Good for iterating descriptions, takeaways, and video ordering with zero API calls

#### Google Slides (for team sharing)

Generate a Google Slides presentation via the Slides API with videos embedded from Google Drive. The pattern:

1. **Upload videos to Drive** into a named folder (cache file IDs locally to avoid re-uploading)
2. **Create presentation** with an overview slide (series map) + one detail slide per video
3. **Each detail slide**: Drive video embed (centered, 16:9) + title + description + takeaways below
4. Share the Slides URL with the team

**Setup requirements:**
- OAuth2 credentials (`client_secret_*.json` in project root, gitignored)
- Enable Google Slides API + Google Drive API in Cloud Console
- First run opens browser for Google login, caches token for subsequent runs
- Dependencies: `google-api-python-client`, `google-auth-oauthlib`

**Slides API notes:**
- Video source enum is `"DRIVE"`, not `"GOOGLE_DRIVE"`
- Positions/sizes use EMU (English Metric Units): 1 inch = 914,400 EMU
- Standard widescreen slide is 10" x 5.625" — anything past 5.625" vertically overflows off-screen
- Adding a link to text overrides foreground color to default link teal. Re-apply the color after setting the link.
- `batchUpdate` creates a new presentation each run by default (new URL every time). To update the same deck in place: cache the presentation ID in a JSON file (e.g. `.slides_presentation_id.json`), fetch existing slide IDs, build all new slides, then append `deleteObject` requests for old slides at the end. Delete-at-end is required — the API rejects requests that would leave zero slides at any point.
- **Object ID uniqueness**: when updating an existing presentation, hardcoded IDs like `"overview_slide"` clash with surviving slides during the update. Prefix every object ID with a per-run timestamp: `_p = f"r{int(time.time())}_"` and use `f"{_p}overview_slide"`, `f"{_p}detail_slide_{n}"`, etc.
- **Drive re-upload**: the Drive ID cache prevents re-uploading unchanged videos. If a video is re-rendered, delete its key from the cache file to force a fresh upload. Old Drive files are NOT overwritten — they become orphans. Delete them via `drive.files().delete(fileId=old_id).execute()` if needed.
- **Row overflow on overview grid**: for N videos in a 3-column grid, use `y = y_start + (i // 3) * row_pitch`. With a 5.625" slide, 3 rows of 0.9" boxes at 1.2" pitch starting at y=1.8" fits (bottom at 5.1"). Rows that exceed 5.625" clip silently.
- **Arrow skip for multi-row grids**: skip arrows at every row break — use `if i % 3 == 2: continue`, not `if i == 2: continue`.
- Thumbnails via API show video embeds as black rectangles. They play fine in the actual Slides viewer.
- Corporate Google Workspace may block public sharing permissions — skip `permissions().create()` with `"type": "anyone"` and let the user share through their org's normal sharing flow.

**Dual-output generator pattern:**
Keep one Python script with a `VIDEOS` data structure (title, file path, description, takeaways per video) and `--mode local|slides` flag. Iterate locally for free, push to Slides when ready. Cache Drive file IDs in a JSON file so re-runs skip uploads. Cache the presentation ID separately so re-runs update the same deck in place.

## Common Pitfalls

- After `Transform(A, B)`, scene object is still `A`. After `ReplacementTransform(A, B)`, it's `B`.
- Objects must be added via `self.add()` or animation to be visible.
- `arrange()` recenters — position AFTER arranging.
- `TransformMatchingTex` fails silently on complex formulas — use manual index transforms.
- `DecimalNumber`/`MathTex` in updaters = extremely slow. Use `Text`.
- Updaters on objects added via `LaggedStart` don't work (manim #3950).
- Vary `run_time` — 0.5s snappy, 1-1.5s standard, 2-3s important. Default 1s is monotonous.
- Don't use `wait_until_bookmark()` without `transcription_model` enabled — it throws. Use `tracker.duration` instead.
- Beat dependencies: `BEATS = [5]` crashes if beat 5 uses `self.chart` from beat 2. Include prerequisite beats.
- Manim Sideview (VS Code extension) renders from the file's directory, not the project root. Creates a local `media/` cache next to the scene file. Clear it when you get `InvalidDataError` on stale partial movie files.
- **Terminal render + frame extraction:** Claude can render via Bash (`manim render -ql <path/to/file>.py <SceneName>`) and extract frames (`ffmpeg -y -i <video>.mp4 -ss <seconds> -vframes 1 -update 1 /tmp/frame.png`) to visually review the output without the user needing to open the video.
- `Text()` at small font sizes (12-14px) crushes letters together — Pango has no letter spacing control on `Text`. Use `MarkupText` with `<span letter_spacing="300">` as default for any text at `FONT_XS` or smaller. Value is Pango units (1024 = 1pt). Don't use `scale_to_fit_width` on text lists — it makes short words huge and long words tiny. Escape `&` as `&amp;` in MarkupText.
- **Label overlaps on number lines** — when multiple dots are close together, use linearly increasing heights with thin arrows from label to dot. Don't alternate up/down or use clever patterns — simple ascending heights always work: `label_heights = [0.6, 1.0, 1.4, 1.8, 2.2, 2.6]`.
- **Jargon** — use terms from the actual codebase or source material, not invented words. If the source doesn't name a concept, describe it plainly rather than coining new jargon.
