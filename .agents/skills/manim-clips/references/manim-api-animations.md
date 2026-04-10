# Manim API Reference — Animations

> Manim Community v0.20.1 (Feb 2026). Source: github.com/ManimCommunity/manim

## Table of Contents
- [Creation](#creation)
- [Transform](#transform)
- [Fading](#fading)
- [Growing](#growing)
- [Indication](#indication)
- [Composition](#composition)
- [Movement](#movement)
- [Rotation](#rotation)
- [Numbers & Updaters](#numbers--updaters)

---

## Creation

`from manim import *` — all classes below are auto-imported.

### Create
```python
Create(mobject, lag_ratio=1.0, introducer=True, **kwargs)
```
Incrementally draw a VMobject by tracing its path.

### Uncreate
```python
Uncreate(mobject, reverse_rate_function=True, remover=True, **kwargs)
```
Reverse of Create — erase a VMobject.

### DrawBorderThenFill
```python
DrawBorderThenFill(vmobject, run_time=2, rate_func=double_smooth, stroke_width=2, stroke_color=None, introducer=True, **kwargs)
```
Draw border outline first, then fill with color.

### Write
```python
Write(vmobject, rate_func=linear, reverse=False, **kwargs)
```
Simulate hand-writing text or hand-drawing a VMobject.

### Unwrite
```python
Unwrite(vmobject, rate_func=linear, reverse=True, **kwargs)
```
Simulate hand-erasing text.

### SpiralIn
```python
SpiralIn(shapes, scale_factor=8, fade_in_fraction=0.3, **kwargs)
```
Mobjects fly in on spiral trajectories.

### ShowIncreasingSubsets
```python
ShowIncreasingSubsets(group, suspend_mobject_updating=False, int_func=np.floor, reverse_rate_function=False, **kwargs)
```
Show submobjects one at a time, keeping all previous ones visible.

### ShowSubmobjectsOneByOne
```python
ShowSubmobjectsOneByOne(group, int_func=np.ceil, **kwargs)
```
Show one submobject at a time, hiding previous ones.

### AddTextLetterByLetter
```python
AddTextLetterByLetter(text, time_per_char=0.1, rate_func=linear, run_time=None, introducer=True, **kwargs)
```
Typewriter effect — show a `Text` letter by letter.

### RemoveTextLetterByLetter
```python
RemoveTextLetterByLetter(text, time_per_char=0.1, rate_func=linear, reverse_rate_function=True, remover=True, **kwargs)
```
Remove a `Text` letter by letter.

### TypeWithCursor
```python
TypeWithCursor(text, cursor, buff=0.1, keep_cursor_y=True, leave_cursor_on=True, time_per_char=0.1, **kwargs)
```
Letter-by-letter with a blinking cursor mobject.

### UntypeWithCursor
```python
UntypeWithCursor(text, cursor=None, time_per_char=0.1, reverse_rate_function=True, remover=True, **kwargs)
```
Reverse of TypeWithCursor.

---

## Transform

### Transform
```python
Transform(mobject, target_mobject=None, path_func=None, path_arc=0, path_arc_axis=OUT, replace_mobject_with_target_in_scene=False, **kwargs)
```
Morph one mobject into another. **After Transform(A, B), the scene object is still A** (just looks like B).

### ReplacementTransform
```python
ReplacementTransform(mobject, target_mobject, **kwargs)
```
Like Transform, but **replaces A with B in the scene** — B is now the live object.

### TransformFromCopy
```python
TransformFromCopy(mobject, target_mobject, **kwargs)
```
Preserves original, transforms a copy to the target.

### ClockwiseTransform / CounterclockwiseTransform
```python
ClockwiseTransform(mobject, target_mobject, path_arc=-PI, **kwargs)
CounterclockwiseTransform(mobject, target_mobject, path_arc=PI, **kwargs)
```
Transform along a circular arc path.

### MoveToTarget
```python
MoveToTarget(mobject, **kwargs)
```
Animate to `mobject.target` (set via `mobject.generate_target()`).

### FadeTransform
```python
FadeTransform(mobject, target_mobject, stretch=True, dim_to_match=1, **kwargs)
```
Cross-fade one mobject into another.

### FadeTransformPieces
```python
FadeTransformPieces(mobject, target_mobject, **kwargs)
```
Cross-fade submobjects individually.

### ApplyMethod
```python
ApplyMethod(method, *args, **kwargs)
```
Animate a mobject method call. **Prefer `.animate` syntax instead:**
```python
self.play(circle.animate.shift(RIGHT))  # preferred
self.play(ApplyMethod(circle.shift, RIGHT))  # equivalent but verbose
```

### ApplyFunction
```python
ApplyFunction(function, mobject, **kwargs)
```
Apply arbitrary function to a mobject copy, animate the transition.

### ApplyMatrix
```python
ApplyMatrix(matrix, mobject, about_point=ORIGIN, **kwargs)
```
Apply a matrix transformation.

### ApplyComplexFunction
```python
ApplyComplexFunction(function, mobject, **kwargs)
```
Apply complex-valued function to mobject points.

### FadeToColor
```python
FadeToColor(mobject, color, **kwargs)
```
Animate color change.

### ScaleInPlace
```python
ScaleInPlace(mobject, scale_factor, **kwargs)
```
Scale without changing position.

### ShrinkToCenter
```python
ShrinkToCenter(mobject, **kwargs)
```
Shrink to a point at center.

### Restore
```python
Restore(mobject, **kwargs)
```
Animate back to `mobject.save_state()`.

### CyclicReplace / Swap
```python
CyclicReplace(*mobjects, path_arc=PI/2, **kwargs)
Swap(*mobjects, path_arc=PI/2, **kwargs)  # alias for 2 mobjects
```
Rotate mobjects through each other's positions.

---

## Fading

### FadeIn
```python
FadeIn(*mobjects, shift=None, target_position=None, scale=1, **kwargs)
```
Fade mobjects in. Optional directional shift or scale.
```python
self.play(FadeIn(text, shift=UP))        # slide up while fading in
self.play(FadeIn(text, scale=0.5))       # grow from half size
```

### FadeOut
```python
FadeOut(*mobjects, shift=None, target_position=None, scale=1, **kwargs)
```
Fade mobjects out. Same optional params as FadeIn.

---

## Growing

### GrowFromCenter
```python
GrowFromCenter(mobject, point_color=None, **kwargs)
```
Grow from center point to full size.

### GrowFromPoint
```python
GrowFromPoint(mobject, point, point_color=None, **kwargs)
```
Grow from a specific point.

### GrowFromEdge
```python
GrowFromEdge(mobject, edge, point_color=None, **kwargs)
```
Grow from a bounding box edge (UP, DOWN, LEFT, RIGHT, etc).

### GrowArrow
```python
GrowArrow(arrow, point_color=None, **kwargs)
```
Grow an Arrow from its start toward its tip.

### SpinInFromNothing
```python
SpinInFromNothing(mobject, angle=PI/2, point_color=None, **kwargs)
```
Spin + grow from center.

---

## Indication

### Indicate
```python
Indicate(mobject, scale_factor=1.2, color=PURE_YELLOW, rate_func=there_and_back, **kwargs)
```
Temporarily enlarge and recolor to draw attention.

### Flash
```python
Flash(point, line_length=0.2, num_lines=12, flash_radius=0.1, line_stroke_width=3, color=PURE_YELLOW, run_time=1.0, **kwargs)
```
Burst of lines radiating from a point.

### FocusOn
```python
FocusOn(focus_point, opacity=0.2, color=GREY, run_time=2, **kwargs)
```
Spotlight shrinking to a point.

### Circumscribe
```python
Circumscribe(mobject, shape=Rectangle, fade_in=False, fade_out=False, time_width=0.3, buff=SMALL_BUFF, color=PURE_YELLOW, run_time=1, stroke_width=DEFAULT_STROKE_WIDTH, **kwargs)
```
Draw a temporary outline around a mobject.

### ShowPassingFlash
```python
ShowPassingFlash(mobject, time_width=0.1, **kwargs)
```
A sliver of light traveling along a VMobject path.

### ApplyWave
```python
ApplyWave(mobject, direction=UP, amplitude=0.2, wave_func=smooth, time_width=1, ripples=1, run_time=2, **kwargs)
```
Send a wave distortion through a mobject.

### Wiggle
```python
Wiggle(mobject, scale_value=1.1, rotation_angle=0.01*TAU, n_wiggles=6, run_time=2, **kwargs)
```
Wiggle a mobject back and forth.

### Blink
```python
Blink(mobject, time_on=0.5, time_off=0.5, blinks=1, hide_at_end=False, **kwargs)
```
Blink a mobject on/off.

---

## Composition

### AnimationGroup
```python
AnimationGroup(*animations, group=None, run_time=None, rate_func=linear, lag_ratio=0, **kwargs)
```
Play multiple animations simultaneously. `lag_ratio=0` = all at once.

### Succession
```python
Succession(*animations, lag_ratio=1, **kwargs)
```
Play animations one after another (sequential).

### LaggedStart
```python
LaggedStart(*animations, lag_ratio=0.05, **kwargs)
```
Staggered start — each animation begins slightly after the previous.

### LaggedStartMap
```python
LaggedStartMap(animation_class, mobject, arg_creator=None, run_time=2, lag_ratio=0.05, **kwargs)
```
Apply an animation class to all submobjects with staggered timing.
```python
self.play(LaggedStartMap(FadeIn, vgroup, lag_ratio=0.1))
```

---

## Movement

### MoveAlongPath
```python
MoveAlongPath(mobject, path, suspend_mobject_updating=False, **kwargs)
```
Move a mobject along a VMobject path.

### Homotopy
```python
Homotopy(homotopy, mobject, run_time=3, **kwargs)
```
Transform points via function `(x, y, z, t) -> (x', y', z')` where t goes 0→1.

### ComplexHomotopy
```python
ComplexHomotopy(complex_homotopy, mobject, **kwargs)
```
Homotopy using complex number coordinates.

### PhaseFlow
```python
PhaseFlow(function, mobject, virtual_time=1, rate_func=linear, **kwargs)
```
Apply vector field flow to mobject points.

---

## Rotation

### Rotate
```python
Rotate(mobject, angle=PI, axis=OUT, about_point=None, about_edge=None, **kwargs)
```
Transform-based rotation (interpolates between start and end). Good for one-shot rotations.

### Rotating
```python
Rotating(mobject, angle=TAU, axis=OUT, about_point=None, about_edge=None, run_time=5, rate_func=linear, **kwargs)
```
Continuous rotation animation. Better for spinning effects.

---

## Numbers & Updaters

### ChangeDecimalToValue
```python
ChangeDecimalToValue(decimal_mob, target_number, **kwargs)
```
Animate a DecimalNumber changing to a new value.

### ChangingDecimal
```python
ChangingDecimal(decimal_mob, number_update_func, **kwargs)
```
Continuously update a DecimalNumber via a function.

---

## Rate Functions

All rate functions take `t` in [0, 1] and return a float:

| Function | Behavior |
|----------|----------|
| `linear` | Constant speed |
| `smooth` | Smooth acceleration/deceleration (default for most) |
| `rush_into` | Fast start, slow end |
| `rush_from` | Slow start, fast end |
| `slow_into` | Gradual deceleration |
| `there_and_back` | Forward then reverse |
| `there_and_back_with_pause` | Forward, pause, reverse |
| `double_smooth` | Smooth in two phases |
| `running_start` | Begins with momentum |
| `wiggle` | Sinusoidal oscillation |
| `not_quite_there` | Partial progress (undershoots) |
| `lingering` | Slows down early |
| `exponential_decay` | Exponential approach |
| `smoothstep` | 1st order SmoothStep (zero speed at endpoints) |
| `smootherstep` | 2nd order SmoothStep |
| `smoothererstep` | 3rd order SmoothStep |
| `squish_rate_func(func, a, b)` | Compress function to interval [a, b] |

**Standard easing functions** (all have `ease_in_*`, `ease_out_*`, `ease_in_out_*` variants):
sine, quad, cubic, quart, quint, expo, circ, back, elastic, bounce
