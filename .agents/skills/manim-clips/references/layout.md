# Layout and Visual Design Reference

## Positioning

### Relative positioning (always prefer)
```python
label.next_to(matrix, LEFT, buff=0.5)
group.arrange(DOWN, buff=0.4)
heading.to_edge(UP, buff=0.5)
mat.to_corner(UL, buff=0.8)
```

### After arranging, THEN position
```python
items = VGroup(a, b, c).arrange(RIGHT, buff=1.0)
items.next_to(heading, DOWN, buff=0.6)
```

### Code blocks — single Text with line_spacing
Don't use VGroup of individual Text lines — they overlap. Use a single Text with newlines:

```python
code = Text(
    "def construct_prompt(task):\n"
    "    examples = retrieve(task)\n"
    "    return format(examples)",
    font_size=13, color=GRAY_A, font="Monospace",
    line_spacing=1.4,
)
```

### Lists — simple stagger, no arrows
Arrows between text items tend to overlap with the text. Use a plain staggered list:

```python
steps = VGroup(
    Text("step one", font_size=24),
    Text("step two", font_size=24),
).arrange(DOWN, aligned_edge=LEFT, buff=0.45)

self.play(LaggedStart(*[FadeIn(s, shift=RIGHT * 0.3) for s in steps], lag_ratio=0.12))
```

## Transforms

| Animation | After it runs | Use when |
|---|---|---|
| `Transform(A, B)` | A is still in scene, looks like B | Chaining transforms on same source |
| `ReplacementTransform(A, B)` | B is in scene, A is gone | One-shot replacement |
| `TransformMatchingShapes(A, B)` | Matches by shape hash | Text/shape rearrangements |
| `TransformMatchingTex(A, B)` | Matches TeX substrings | Formula transforms |
| `FadeTransform(A, B)` | Cross-fade | When morphing looks ugly |

## Animation Composition

```python
# Simultaneous
self.play(FadeIn(a), FadeIn(b))

# Staggered (much better than all-at-once)
self.play(LaggedStart(*[FadeIn(m) for m in items], lag_ratio=0.15))

# Sequential within a single play
self.play(Succession(FadeIn(a), FadeIn(b), FadeIn(c)))
```

Use `Wait(duration)` animation class inside `Succession`, NOT `self.wait()`.

## Timing

- 0.3-0.5s: snappy transitions, quick labels
- 1-1.5s: standard animations
- 2-3s: important reveals, complex transforms
- `self.wait(0.5)`: brief breath
- `self.wait(2)`: let it sink in
- Don't rely on `self.wait(dur - X)` math for exact timing — it's fragile. Render longer and let ffmpeg handle final length.

## Rate Functions

- `smooth` (default) — natural acceleration/deceleration
- `linear` — constant speed, mechanical movements
- `rush_into` — accelerates
- `rush_from` — decelerates
- `double_smooth` — extra smooth, premium feel

## Colors

### Dark background palette
- Background: `BLACK`
- Primary accents: `BLUE_C`, `YELLOW_C`, `GREEN_C`, `RED_C`
- Text: `WHITE` or `GRAY_A` for primary, `GRAY_B`/`GRAY_C` for secondary
- Brackets/structural: `GRAY_B`

### Avoid
- `PURE_RED`, `PURE_GREEN`, `PURE_BLUE` — bleed on video compression
- More than 3-4 accent colors per scene

## Typography

- `Text()` for regular text (fast, Pango-based)
- `Tex()`/`MathTex()` only when you need LaTeX
- 2-3 font sizes: title (~42), body (~26), annotation (~20)

## Section Cleanup

FadeOut everything at the end of each section. Don't leave objects faded/transparent. If you need something later, recreate it fresh.

```python
def _section_one(self):
    # ... build and animate ...
    self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
```

## Camera (MovingCameraScene)

```python
self.play(self.camera.frame.animate.scale(0.5))     # Zoom
self.play(self.camera.frame.animate.move_to(target)) # Pan
self.camera.frame.save_state()
self.play(Restore(self.camera.frame))                # Restore
```
