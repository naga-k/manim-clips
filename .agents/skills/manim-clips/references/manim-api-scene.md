# Manim API Reference — Scene & Utilities

> Manim Community v0.20.1 (Feb 2026). Source: github.com/ManimCommunity/manim

## Table of Contents
- [Scene Methods](#scene-methods)
- [Scene Types](#scene-types)
- [Constants & Directions](#constants--directions)
- [Colors](#colors)
- [Config](#config)
- [Module Index](#module-index)

---

## Scene Methods

### Core Animation
```python
self.play(*animations, run_time=None, rate_func=smooth, **kwargs)
```
Play one or more animations. Multiple animations play simultaneously.

```python
self.wait(duration=1, stop_condition=None, frozen_frame=None)
```
Pause. `frozen_frame=True` avoids updater ticks during wait.

```python
self.pause(duration=1)
```
Frozen frame pause (no updaters run).

### Mobject Management
```python
self.add(*mobjects)          # Add to scene (displays immediately)
self.remove(*mobjects)       # Remove from scene
self.clear()                 # Remove everything
self.replace(old, new)       # Swap preserving draw order
self.bring_to_front(*mobs)   # Move to top of draw order
self.bring_to_back(*mobs)    # Move to bottom of draw order
```

### Organization
```python
self.next_section(name="unnamed", section_type=DefaultSectionType.NORMAL, skip_animations=False)
```
Create section breaks. With `--save_sections` flag, renders each section as a separate file.

### Audio
```python
self.add_sound(sound_file, time_offset=0, gain=None)
self.add_subcaption(content, duration=1, offset=0)
```

### Lifecycle Hooks
```python
def setup(self): ...       # Called before construct()
def construct(self): ...   # Main animation logic (override this)
def tear_down(self): ...   # Called after construct()
```

---

## Scene Types

### Scene
Base scene class. Most animations use this.

### MovingCameraScene
Camera can pan and zoom.
```python
class MyScene(MovingCameraScene):
    def construct(self):
        self.camera.frame.animate.move_to(point)
        self.camera.frame.animate.set(width=8)  # zoom
```

### ThreeDScene
3D scene with camera angles.
```python
class MyScene(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=75*DEGREES, theta=-45*DEGREES)
        self.begin_ambient_camera_rotation(rate=0.1)
```

### ZoomedScene
Scene with a zoomed-in inset display.

### VectorSpaceScene
Pre-built vector space with axes and vector operations.

---

## Constants & Directions

### Direction Vectors
```python
UP    = np.array([0, 1, 0])
DOWN  = np.array([0, -1, 0])
LEFT  = np.array([-1, 0, 0])
RIGHT = np.array([1, 0, 0])
OUT   = np.array([0, 0, 1])   # toward viewer
IN    = np.array([0, 0, -1])  # away from viewer

UL = UP + LEFT      # upper-left
UR = UP + RIGHT     # upper-right
DL = DOWN + LEFT    # lower-left
DR = DOWN + RIGHT   # lower-right

ORIGIN = np.array([0, 0, 0])
```

### Angles
```python
PI = 3.14159...
TAU = 2 * PI        # full rotation
DEGREES = TAU / 360  # multiply: 45 * DEGREES
```

### Buffs (spacing)
```python
SMALL_BUFF = 0.1
MED_SMALL_BUFF = 0.25
MED_LARGE_BUFF = 0.5
LARGE_BUFF = 1.0
DEFAULT_BUFF = MED_SMALL_BUFF  # 0.25
```

### Frame Dimensions
```python
config.frame_width   # default 14.22 (16:9) or 8
config.frame_height  # default 8
FRAME_WIDTH = config.frame_width
FRAME_HEIGHT = config.frame_height
```

---

## Colors

### Manim Color Constants
Use `_C` variants for video (pure colors bleed on compression):

```python
# Blues
BLUE, BLUE_A, BLUE_B, BLUE_C, BLUE_D, BLUE_E
DARK_BLUE, TEAL, TEAL_A-E

# Reds
RED, RED_A, RED_B, RED_C, RED_D, RED_E
MAROON, MAROON_A-E, PINK

# Greens
GREEN, GREEN_A, GREEN_B, GREEN_C, GREEN_D, GREEN_E

# Yellows/Oranges
YELLOW, YELLOW_A-E, GOLD, GOLD_A-E
ORANGE

# Grays
WHITE, GRAY_A, GRAY_B, GRAY_C, GRAY_D, GRAY_E (GRAY_A=lightest)
GREY = GRAY  # alias
LIGHT_GRAY, DARK_GRAY, DARKER_GREY
BLACK

# Pure (use sparingly — bleed on compression)
PURE_RED, PURE_GREEN, PURE_BLUE

# Special
PURPLE, PURPLE_A-E
LOGO_WHITE, LOGO_GREEN, LOGO_BLUE, LOGO_RED
```

### ManimColor API
```python
from manim import ManimColor
c = ManimColor("#ff0000")
c = ManimColor.from_rgb((1, 0, 0))
c = ManimColor.from_hex("#ff0000")
c.to_hex() -> str
c.to_rgb() -> tuple
```

---

## Config

Set at top of file (before class definition) or via CLI flags:

```python
from manim import *

config.background_color = BLACK
config.frame_width = 14.22
config.frame_height = 8
config.pixel_width = 1920
config.pixel_height = 1080
```

### CLI Quality Flags
```
-ql   480p15   (fast dev)
-qm   720p30   (medium)
-qh   1080p60  (high)
-qk   2160p60  (4K)
-s    last frame only as PNG (fastest layout check)
```

### CLI Flags
```
--save_sections    # render each next_section() separately
--disable_caching  # force full re-render
-p                 # preview after render
-a                 # render all scenes in file
```

---

## Module Index

Complete list of public API modules (all auto-imported via `from manim import *`):

### Animations
| Module | Key Classes |
|--------|-------------|
| `animation.animation` | `Animation` (base) |
| `animation.changing` | `AnimatedBoundary`, `TracedPath` |
| `animation.composition` | `AnimationGroup`, `Succession`, `LaggedStart`, `LaggedStartMap` |
| `animation.creation` | `Create`, `Uncreate`, `Write`, `Unwrite`, `DrawBorderThenFill`, `SpiralIn`, `AddTextLetterByLetter`, `TypeWithCursor` |
| `animation.fading` | `FadeIn`, `FadeOut` |
| `animation.growing` | `GrowFromCenter`, `GrowFromPoint`, `GrowFromEdge`, `GrowArrow`, `SpinInFromNothing` |
| `animation.indication` | `Indicate`, `Flash`, `FocusOn`, `Circumscribe`, `ShowPassingFlash`, `ApplyWave`, `Wiggle`, `Blink` |
| `animation.movement` | `Homotopy`, `MoveAlongPath`, `PhaseFlow`, `ComplexHomotopy` |
| `animation.numbers` | `ChangeDecimalToValue`, `ChangingDecimal` |
| `animation.rotation` | `Rotate`, `Rotating` |
| `animation.speedmodifier` | `ChangeSpeed` |
| `animation.transform` | `Transform`, `ReplacementTransform`, `TransformFromCopy`, `MoveToTarget`, `FadeTransform`, `ApplyMethod`, `ApplyFunction`, `ApplyMatrix`, `CyclicReplace`, `Swap` |
| `animation.transform_matching_parts` | `TransformMatchingTex`, `TransformMatchingShapes` |
| `animation.updaters` | `always_redraw`, `always_shift`, `always_rotate`, `f_always`, `turn_animation_into_updater` |

### Mobjects
| Module | Key Classes |
|--------|-------------|
| `mobject.mobject` | `Mobject`, `Group` |
| `mobject.types.vectorized_mobject` | `VMobject`, `VGroup`, `VDict` |
| `mobject.geometry.arc` | `Arc`, `Circle`, `Dot`, `Ellipse`, `Annulus`, `AnnularSector`, `Sector`, `CubicBezier` |
| `mobject.geometry.line` | `Line`, `DashedLine`, `Arrow`, `Vector`, `DoubleArrow`, `Angle`, `RightAngle` |
| `mobject.geometry.polygram` | `Polygon`, `Rectangle`, `Square`, `RoundedRectangle`, `RegularPolygon`, `Triangle`, `Star` |
| `mobject.geometry.shape_matchers` | `SurroundingRectangle`, `BackgroundRectangle`, `Cross`, `Underline` |
| `mobject.geometry.labeled` | `LabeledLine`, `LabeledArrow`, `LabeledDot` |
| `mobject.text.text_mobject` | `Text`, `MarkupText`, `Paragraph` |
| `mobject.text.tex_mobject` | `MathTex`, `Tex`, `BulletedList`, `Title` |
| `mobject.text.code_mobject` | `Code` |
| `mobject.text.numbers` | `DecimalNumber`, `Integer` |
| `mobject.svg.brace` | `Brace`, `BraceLabel`, `BraceText`, `BraceBetweenPoints`, `ArcBrace` |
| `mobject.table` | `Table`, `MathTable`, `MobjectTable`, `IntegerTable`, `DecimalTable` |
| `mobject.matrix` | `Matrix`, `DecimalMatrix`, `IntegerMatrix`, `MobjectMatrix` |
| `mobject.graph` | `Graph`, `DiGraph` |
| `mobject.graphing.coordinate_systems` | `Axes`, `ThreeDAxes`, `NumberPlane`, `ComplexPlane` |
| `mobject.graphing.number_line` | `NumberLine` |
| `mobject.graphing.functions` | `ParametricFunction`, `FunctionGraph`, `ImplicitFunction` |
| `mobject.value_tracker` | `ValueTracker`, `ComplexValueTracker` |
| `mobject.vector_field` | `VectorField`, `ArrowVectorField`, `StreamLines` |
| `mobject.three_d.three_dimensions` | `Surface`, `Sphere`, `Torus`, `Cylinder`, `Cone`, `Arrow3D`, `Line3D`, `Dot3D` |
| `mobject.types.image_mobject` | `ImageMobject` |
| `mobject.frame` | `FullScreenRectangle`, `ScreenRectangle` |

### Scenes
| Module | Key Classes |
|--------|-------------|
| `scene.scene` | `Scene` |
| `scene.moving_camera_scene` | `MovingCameraScene` |
| `scene.three_d_scene` | `ThreeDScene` |
| `scene.zoomed_scene` | `ZoomedScene` |
| `scene.vector_space_scene` | `VectorSpaceScene` |

### Utilities
| Module | Key Exports |
|--------|-------------|
| `utils.rate_functions` | `smooth`, `linear`, `rush_into`, `rush_from`, `there_and_back`, etc. |
| `utils.color` | `ManimColor`, color constants |
| `utils.space_ops` | `angle_between_vectors`, `normalize`, `rotation_matrix` |
| `utils.bezier` | Bézier curve utilities |
