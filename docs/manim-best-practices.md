# Manim Best Practices (Community Edition v0.20.x)

## Scene Structure

### Lifecycle
- `setup()` for initialization (background color, shared mobjects, config)
- `construct()` for animation logic only
- Break `construct()` into helper methods: `_build_intro()`, `_animate_proof()`, etc.

### Sections (huge for dev speed)
```python
def construct(self):
    self.next_section("Intro")
    self._build_intro()

    self.next_section("Proof", skip_animations=True)  # Skip during dev
    self._build_proof()

    self.next_section("Conclusion")
    self._build_conclusion()
```

### Scene Types
- `Scene` -- static camera, 2D (default)
- `MovingCameraScene` -- required for zoom/pan
- `ZoomedScene` -- picture-in-picture zoom
- `ThreeDScene` -- 3D with camera orientation
- `VoiceoverScene` -- for narration sync (manim-voiceover plugin)

## Animation Guide

### Transform Taxonomy
| Animation | Behavior | Use When |
|---|---|---|
| `Transform(A, B)` | Morphs A to look like B. A stays in scene. | Chaining multiple transforms on same source |
| `ReplacementTransform(A, B)` | A removed, B replaces it. | One-shot replacement, reference B afterward |
| `TransformMatchingShapes(A, B)` | Auto-matches submobjects by shape. | Text/shape rearrangements |
| `TransformMatchingTex(A, B)` | Matches TeX substrings. | Simple formula transforms, use `key_map` for substitutions |
| `FadeTransform(A, B)` | Cross-fade. | When standard morphing produces ugly intermediates |

**Critical:** After `Transform(A, B)`, scene object is still `A`. After `ReplacementTransform(A, B)`, scene object is `B`.

### .animate syntax (preferred for simple changes)
```python
self.play(square.animate.shift(RIGHT).rotate(PI/4).set_color(BLUE))
```

### Timing
- Default `run_time` = 1s. Vary it!
- 0.3-0.5s: snappy transitions
- 1-1.5s: standard
- 2-3s: important reveals
- `self.wait(0.5)` brief pause, `self.wait(2)` let it sink in

### Rate Functions (Easing)
- `smooth` (default) -- natural acceleration/deceleration
- `linear` -- constant speed, mechanical movements
- `rush_into` -- accelerates, building momentum
- `rush_from` -- decelerates, settling/landing
- `double_smooth` -- extra smooth, premium feel
- `ease_out_bounce` -- sparingly, playful emphasis
- CSS-style: `ease_in_sine`, `ease_out_cubic`, `ease_in_out_expo`

### Composition
- **Simultaneous:** multiple animations in one `self.play()` call
- **Sequential:** separate `self.play()` calls, or `Succession(anim1, anim2)`
- **Staggered:** `LaggedStart(*animations, lag_ratio=0.1)` -- much better than all-at-once
- `LaggedStartMap(FadeIn, vgroup)` -- shorthand for group stagger
- Use `Wait(duration)` animation class inside `Succession`, NOT `self.wait()`

### Camera Work (MovingCameraScene)
```python
self.play(self.camera.frame.animate.scale(0.5))  # Zoom in
self.play(self.camera.frame.animate.move_to(obj))  # Pan
self.camera.frame.save_state()
# ... camera work ...
self.play(Restore(self.camera.frame))
```

## Visual Design

### Colors (dark background)
- Background: `#1c1c2e` or `DARK_BLUE`
- Accents: BLUE, YELLOW, GREEN, RED (3Blue1Brown palette)
- Stick to 3-4 accent colors per scene
- Use shade variants: `_C` default, `_D/_E` darker, `_A/_B` highlights
- **Avoid** `PURE_RED`, `PURE_GREEN`, `PURE_BLUE` -- bleed on video compression. Use `RED_C`, `GREEN_C`, `BLUE_C`
- Text on dark: WHITE or GRAY_A. Secondary: GRAY_B or GRAY_C

### Typography
- `Text()` for regular text (faster). `Tex()`/`MathTex()` only for LaTeX.
- 2-3 font sizes: title, body, annotation
- Limit to 2 fonts

### Layout
- Prefer relative positioning: `.next_to(other, DOWN, buff=0.3)`
- `VGroup(*items).arrange(DOWN, buff=0.4)` for vertical lists
- `arrange_in_grid(rows=2, buff=0.5)` for grids
- **Gotcha:** `arrange()` recenters everything. Position the group AFTER arranging.
- Keep margin from edges: `.to_edge(UP, buff=0.5)`

### Z-index
- Higher z_index renders on top
- `self.bring_to_front(mob)` / `self.bring_to_back(mob)`

## Performance

### Avoid These
1. `DecimalNumber`/`MathTex` in updaters -- extremely slow, gets progressively worse
2. `always_redraw` with TeX objects -- reconstructs every frame
3. Axes + updaters together -- dramatic performance drops

### Do This
- Render at `-ql` (480p 15fps) during dev
- Use `self.next_section(skip_animations=True)` for sections you're not working on
- Use `Text()` instead of `Tex()` when LaTeX not needed
- Use `VGroup` updaters over individual updaters
- Use `put_start_and_end_on()` in updaters instead of `.become()`
- Use `suspend_updating()` / `resume_updating()` when objects don't need updates

## Audio Sync (manim-voiceover)

### Basic pattern
```python
from manim_voiceover import VoiceoverScene
from manim_voiceover.services.elevenlabs import ElevenLabsService

class MyScene(VoiceoverScene):
    def construct(self):
        self.set_speech_service(ElevenLabsService(voice_name="Adam"))

        with self.voiceover("This circle appears.") as tracker:
            self.play(Create(circle), run_time=tracker.duration)
```

### Bookmark sync (precise timing)
```python
with self.voiceover(
    "Here's a <bookmark mark='circle'/>circle and a <bookmark mark='sq'/>square."
) as tracker:
    self.wait_until_bookmark("circle")
    self.play(Create(circle))
    self.wait_until_bookmark("sq")
    self.play(Create(square))
```

Audio is cached -- re-renders don't regenerate speech.

## Common Pitfalls
- After `Transform(A,B)`, reference `A` not `B`
- Objects must be added to scene via `self.add()` or animation to be visible
- `arrange()` recenters everything -- position after
- `TransformMatchingTex` fails silently on complex formulas -- fall back to manual index transforms
- Use `--disable_caching` during dev to avoid stale results
- Test complex LaTeX in standalone `.tex` first
- Updaters on objects added via `LaggedStart` are broken (issue #3950) -- add objects with `self.add()` after animation, then attach updaters
