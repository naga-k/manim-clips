# Manim API Reference — Mobjects

> Manim Community v0.20.1 (Feb 2026). Source: github.com/ManimCommunity/manim

## Table of Contents
- [Mobject Base Methods](#mobject-base-methods)
- [Geometry: Arcs & Circles](#geometry-arcs--circles)
- [Geometry: Lines & Arrows](#geometry-lines--arrows)
- [Geometry: Polygons & Rectangles](#geometry-polygons--rectangles)
- [Geometry: Shape Matchers](#geometry-shape-matchers)
- [Geometry: Labeled](#geometry-labeled)
- [Text](#text)
- [LaTeX (Tex / MathTex)](#latex-tex--mathtex)
- [Code](#code)
- [Braces](#braces)
- [Tables](#tables)
- [Matrices](#matrices)
- [Graphing (Axes, Plots)](#graphing-axes-plots)
- [Graphs (Nodes & Edges)](#graphs-nodes--edges)
- [Value Trackers](#value-trackers)
- [Groups](#groups)

---

## Mobject Base Methods

Every mobject inherits these. `Self` return type means methods are chainable.

### Positioning
```python
.move_to(point_or_mobject, aligned_edge=ORIGIN) -> Self
.shift(*vectors) -> Self
.next_to(mobject_or_point, direction=RIGHT, buff=DEFAULT_BUFF, aligned_edge=ORIGIN) -> Self
.align_to(mobject_or_point, direction=ORIGIN) -> Self
.to_edge(edge=LEFT, buff=DEFAULT_BUFF) -> Self
.to_corner(corner=DL, buff=DEFAULT_BUFF) -> Self
.center() -> Self
```

### Scaling & Transform
```python
.scale(scale_factor, about_point=None, about_edge=None) -> Self
.stretch(factor, dim, about_point=None, about_edge=None) -> Self
.rotate(angle, axis=OUT, about_point=None) -> Self
.flip(axis=UP) -> Self
.apply_matrix(matrix) -> Self
```

### Styling
```python
.set_color(color, family=True) -> Self
.set_color_by_gradient(*colors) -> Self
.set_opacity(opacity) -> Self  # VMobject
.set_fill(color=None, opacity=None, family=True) -> Self  # VMobject
.set_stroke(color=None, width=None, opacity=None, family=True) -> Self  # VMobject
.fade(darkness=0.5) -> Self
```

### Grouping
```python
.add(*mobjects) -> Self
.remove(*mobjects) -> Self
.copy() -> Self  # deep copy
```

### State Management
```python
.save_state() -> Self
.restore() -> Self
.generate_target() -> Self  # for MoveToTarget animation
```

### Updaters
```python
.add_updater(func, call_updater=False) -> Self
.remove_updater(func) -> Self
.clear_updaters(recursive=True) -> Self
.suspend_updating() -> Self
.resume_updating() -> Self
```

### Querying
```python
.get_center() -> Point3D
.get_top() / .get_bottom() / .get_left() / .get_right() -> Point3D
.get_x() / .get_y() / .get_z() -> float
.width / .height / .depth  # properties
```

### Matching
```python
.match_color(mobject) -> Self
.match_width(mobject) / .match_height(mobject) -> Self
.match_x(mobject) / .match_y(mobject) -> Self
```

### Arrangement
```python
.arrange(direction=RIGHT, buff=DEFAULT_BUFF, center=True) -> Self
.arrange_in_grid(rows=None, cols=None, buff=DEFAULT_BUFF) -> Self
```

### The `.animate` Property
Enables fluent animation syntax inside `self.play()`:
```python
self.play(circle.animate.shift(RIGHT).set_color(RED).scale(2))
```
Any chainable method works with `.animate`.

### `set_z_index(z_index)`
Controls render order. Higher = drawn on top.

---

## Geometry: Arcs & Circles

### Circle
```python
Circle(radius=None, color=RED, **kwargs)
```

### Arc
```python
Arc(radius=1.0, start_angle=0, angle=TAU/4, num_components=9, arc_center=ORIGIN, **kwargs)
```

### ArcBetweenPoints
```python
ArcBetweenPoints(start, end, angle=TAU/4, radius=None, **kwargs)
```

### CurvedArrow / CurvedDoubleArrow
```python
CurvedArrow(start_point, end_point, **kwargs)
CurvedDoubleArrow(start_point, end_point, **kwargs)
```

### Dot
```python
Dot(point=ORIGIN, radius=DEFAULT_DOT_RADIUS, stroke_width=0, fill_opacity=1.0, color=WHITE, **kwargs)
```

### AnnotationDot
```python
AnnotationDot(radius=DEFAULT_DOT_RADIUS*1.3, stroke_width=5, stroke_color=WHITE, fill_color=BLUE, **kwargs)
```

### LabeledDot
```python
LabeledDot(label, radius=None, buff=SMALL_BUFF, **kwargs)
```
Label can be `str | SingleStringMathTex | Text | Tex`.

### Ellipse
```python
Ellipse(width=2, height=1, **kwargs)
```

### AnnularSector
```python
AnnularSector(inner_radius=1, outer_radius=2, angle=TAU/4, start_angle=0, fill_opacity=1, stroke_width=0, color=WHITE, **kwargs)
```

### Sector
```python
Sector(radius=1, **kwargs)
```

### Annulus
```python
Annulus(inner_radius=1, outer_radius=2, fill_opacity=1, stroke_width=0, color=WHITE, **kwargs)
```

### CubicBezier
```python
CubicBezier(start_anchor, start_handle, end_handle, end_anchor, **kwargs)
```

---

## Geometry: Lines & Arrows

### Line
```python
Line(start=LEFT, end=RIGHT, buff=0, path_arc=0, **kwargs)
```
Start/end can be `Point3DLike | Mobject`.

### DashedLine
```python
DashedLine(*args, dash_length=DEFAULT_DASH_LENGTH, dashed_ratio=0.5, **kwargs)
```

### Arrow
```python
Arrow(*args, stroke_width=6, buff=MED_SMALL_BUFF, max_tip_length_to_length_ratio=0.25, **kwargs)
```

### Vector
```python
Vector(direction=RIGHT, buff=0, **kwargs)
```
Arrow from origin — used for graphical vectors.

### DoubleArrow
```python
DoubleArrow(*args, **kwargs)
```

### TangentLine
```python
TangentLine(vmob, alpha, length=1, d_alpha=1e-6, **kwargs)
```

### Elbow
```python
Elbow(width=0.2, angle=0, **kwargs)
```
L-shaped right-angle indicator.

### Angle
```python
Angle(line1, line2, radius=None, quadrant=(1,1), other_angle=False, dot=False, elbow=False, **kwargs)
```

### RightAngle
```python
RightAngle(line1, line2, length=None, **kwargs)
```

---

## Geometry: Polygons & Rectangles

### Rectangle
```python
Rectangle(color=WHITE, height=2.0, width=4.0, grid_xstep=None, grid_ystep=None, **kwargs)
```

### Square
```python
Square(side_length=2.0, **kwargs)
```

### RoundedRectangle
```python
RoundedRectangle(corner_radius=0.5, **kwargs)
```

### Polygon
```python
Polygon(*vertices, **kwargs)
```

### RegularPolygon
```python
RegularPolygon(n=6, **kwargs)
```

### Triangle
```python
Triangle(**kwargs)
```
Equilateral triangle (RegularPolygon with n=3).

### Star
```python
Star(n=5, outer_radius=1, inner_radius=None, density=2, start_angle=TAU/4, **kwargs)
```

### Cutout
```python
Cutout(main_shape, *mobjects, **kwargs)
```
Shape with holes cut from it.

### ConvexHull
```python
ConvexHull(*points, tolerance=1e-5, **kwargs)
```

---

## Geometry: Shape Matchers

### SurroundingRectangle
```python
SurroundingRectangle(*mobjects, color=PURE_YELLOW, buff=SMALL_BUFF, corner_radius=0.0, **kwargs)
```

### BackgroundRectangle
```python
BackgroundRectangle(*mobjects, color=None, stroke_width=0, fill_opacity=0.75, buff=0, **kwargs)
```
Uses scene background color by default.

### Cross
```python
Cross(mobject=None, stroke_color=RED, stroke_width=6.0, scale_factor=1.0, **kwargs)
```

### Underline
```python
Underline(mobject, buff=SMALL_BUFF, **kwargs)
```

---

## Geometry: Labeled

### LabeledLine
```python
LabeledLine(label, label_position=0.5, label_config=None, box_config=None, frame_config=None, *args, **kwargs)
```

### LabeledArrow
```python
LabeledArrow(label, label_position=0.5, *args, **kwargs)
```

### LabeledPolygram
```python
LabeledPolygram(*vertex_groups, label, precision=0.01, **kwargs)
```

---

## Text

### Text
```python
Text(
    text,
    fill_opacity=1.0, stroke_width=0,
    color=None, font_size=DEFAULT_FONT_SIZE,
    line_spacing=-1, font="",
    slant=NORMAL, weight=NORMAL,
    t2c=None,  # {"substring": color}
    t2f=None,  # {"substring": font}
    t2g=None,  # {"substring": [color1, color2]}  gradient
    t2s=None,  # {"substring": slant}
    t2w=None,  # {"substring": weight}
    gradient=None,
    tab_width=4, disable_ligatures=False,
    **kwargs
)
```
Pango-rendered text. Supports non-English alphabets. Use for most text.

### MarkupText
```python
MarkupText(
    text,  # PangoMarkup: <b>bold</b>, <i>italic</i>, <span foreground="red">colored</span>
    font_size=DEFAULT_FONT_SIZE,
    font="", slant=NORMAL, weight=NORMAL,
    justify=False,
    **kwargs
)
```
HTML-like markup for inline styling.

### Paragraph
```python
Paragraph(*text, line_spacing=-1, alignment=None, **kwargs)
```
Multi-line text with per-line alignment ("left", "right", "center").

---

## LaTeX (Tex / MathTex)

### MathTex
```python
MathTex(
    *tex_strings,
    arg_separator=" ",
    substrings_to_isolate=None,
    tex_to_color_map=None,
    tex_environment="align*",
    **kwargs
)
```
LaTeX math mode. Use `{{ }}` double braces to isolate submobjects for animation:
```python
eq = MathTex("{{a}}^2 + {{b}}^2 = {{c}}^2")
eq.set_color_by_tex("a", RED)
```

### Tex
```python
Tex(*tex_strings, arg_separator="", tex_environment="center", **kwargs)
```
LaTeX normal mode. Preserves `\color` and `\textcolor`.

### BulletedList
```python
BulletedList(*items, buff=MED_LARGE_BUFF, dot_scale_factor=2, **kwargs)
```

### Title
```python
Title(*text_parts, include_underline=True, underline_buff=MED_SMALL_BUFF, **kwargs)
```
Positioned at top of frame with optional underline.

---

## Code

### Code
```python
Code(
    code_file=None,        # path to file
    code_string=None,      # or inline string
    language=None,          # auto-detected if omitted
    formatter_style="vim",
    tab_width=4,
    add_line_numbers=True,
    line_numbers_from=1,
    background="rectangle",  # or "window"
    background_config=None,
    paragraph_config=None,
)
```

---

## Braces

### Brace
```python
Brace(mobject, direction=DOWN, buff=0.2, sharpness=2, **kwargs)
```
Key methods: `.get_text("label")`, `.get_tex("x^2")`, `.put_at_tip(mobject)`

### BraceLabel
```python
BraceLabel(obj, text, brace_direction=DOWN, label_constructor=MathTex, font_size=DEFAULT_FONT_SIZE, buff=DEFAULT_BUFF, **kwargs)
```

### BraceText
```python
BraceText(obj, text, brace_direction=DOWN, **kwargs)
```
Like BraceLabel but uses `Text` instead of `MathTex`.

### BraceBetweenPoints
```python
BraceBetweenPoints(point_1, point_2, direction=None, **kwargs)
```

### ArcBrace
```python
ArcBrace(arc, direction=LEFT, **kwargs)
```
LEFT = inside the arc, RIGHT = outside.

---

## Tables

### Table
```python
Table(
    table,               # 2D list of strings
    row_labels=None, col_labels=None, top_left_entry=None,
    v_buff=0.8, h_buff=1.3,
    include_outer_lines=False,
    element_to_mobject=Paragraph,
    **kwargs
)
```
Key methods: `.get_cell(pos)`, `.get_entries()`, `.get_row(n)`, `.get_columns()`, `.add_highlighted_cell(pos, color)`

### MathTable
```python
MathTable(table, element_to_mobject=MathTex, **kwargs)
```
Table with LaTeX entries.

### MobjectTable
```python
MobjectTable(table, **kwargs)
```
Table with arbitrary mobject entries.

### IntegerTable / DecimalTable
```python
IntegerTable(table, **kwargs)
DecimalTable(table, element_to_mobject_config={"num_decimal_places": 1}, **kwargs)
```

---

## Matrices

### Matrix
```python
Matrix(matrix, v_buff=0.8, h_buff=1.3, element_to_mobject=MathTex, left_bracket="[", right_bracket="]", **kwargs)
```

### DecimalMatrix
```python
DecimalMatrix(matrix, element_to_mobject=DecimalNumber, element_to_mobject_config={"num_decimal_places": 1}, **kwargs)
```

### IntegerMatrix
```python
IntegerMatrix(matrix, element_to_mobject=Integer, **kwargs)
```

### MobjectMatrix
```python
MobjectMatrix(matrix, **kwargs)
```
Matrix with arbitrary mobject entries.

---

## Graphing (Axes, Plots)

### Axes
```python
Axes(x_range=None, y_range=None, x_length=None, y_length=None, axis_config=None, x_axis_config=None, y_axis_config=None, tips=True, **kwargs)
```
Key methods:
```python
.plot(function, x_range=None, use_vectorized=False, **kwargs) -> ParametricFunction
.plot_implicit_curve(func, **kwargs)
.get_graph_label(graph, label, x_val, direction, buff, color)
.get_area(graph, x_range, color, opacity)
.get_riemann_rectangles(graph, x_range, dx, ...)
.coords_to_point(x, y) -> Point3D   # c2p shorthand
.point_to_coords(point) -> (x, y)   # p2c shorthand
.get_horizontal_line(point) / .get_vertical_line(point)
```

### ThreeDAxes
```python
ThreeDAxes(x_range=(-6,6,1), y_range=(-5,5,1), z_range=(-4,4,1), z_axis_config=None, **kwargs)
```

### NumberPlane
```python
NumberPlane(x_range=None, y_range=None, background_line_style=None, faded_line_style=None, faded_line_ratio=1, **kwargs)
```
Cartesian plane with background grid lines.

### ComplexPlane
Coordinate system for complex numbers. Inherits NumberPlane methods.

### NumberLine
```python
NumberLine(
    x_range=None, length=None, unit_size=1,
    include_ticks=True, tick_size=0.1,
    include_tip=False, include_numbers=False,
    font_size=36, label_direction=DOWN,
    scaling=LinearBase(),
    **kwargs
)
```
Key methods: `.number_to_point(x)`, `.point_to_number(point)`, `.get_number_mobject(x)`

---

## Graphs (Nodes & Edges)

### Graph
```python
Graph(
    vertices,        # list of hashable IDs
    edges,           # list of (u, v) tuples
    labels=False,    # True for auto-labels, or dict for custom
    layout="spring", # "circular", "kamada_kawai", "tree", "partite", "spiral", dict, or function
    layout_scale=2,
    vertex_type=Dot,
    vertex_config={},
    edge_type=Line,
    edge_config={},
    **kwargs
)
```
Undirected graph.

### DiGraph
```python
DiGraph(vertices, edges, labels=False, layout="spring", edge_type=Arrow, **kwargs)
```
Directed graph with arrow edges.

---

## Value Trackers

### ValueTracker
```python
ValueTracker(value=0, **kwargs)
```
Invisible mobject that tracks a float value. Essential for updater-driven animations.
```python
tracker = ValueTracker(0)
number = DecimalNumber().add_updater(lambda m: m.set_value(tracker.get_value()))
self.play(tracker.animate.set_value(10), run_time=3)
```

Methods: `.get_value()`, `.set_value(v)`, `.increment_value(dv)`
Supports `+=`, `-=`, `*=`, `/=` operators.

### ComplexValueTracker
```python
ComplexValueTracker(value=0, **kwargs)
```
Tracks complex numbers. `.get_value()` returns `complex`.

---

## Groups

### VGroup
```python
VGroup(*vmobjects, **kwargs)
```
Group of VMobjects. Supports all Mobject methods plus `.arrange()`, `.arrange_in_grid()`.

### Group
```python
Group(*mobjects, **kwargs)
```
Group of any Mobject types (including non-vectorized).

### VDict
```python
VDict(mapping_or_pairs, show_keys=False, **kwargs)
```
Dict-like VGroup — access submobjects by key.
