from manim import *
from manim_interactive import *
import numpy as np
from manim.typing import Vector3D
from annotated_types import Literal
from math import ceil

# TODO: After making this one, finish the double mirror and 0 mirror setup (0 mirror uses lenses)


# Helpers
def make_grid(
    max_x: int | float,
    max_y: int | float,
    opacity: float = 1,
    tick_length: int | float = 0.25,
    label_resolution: int = 1,
    label_buffer: int | float = 0.125,
    flip_x_labels: bool = False,
    flip_y_labels: bool = False,
    font_size: int = 12,
    tick_resolution: int = 1,
    do_grid: bool = False,
    grid_opacity: float = 0.75,
    grid_line_width: int | float = 2,
) -> tuple[VGroup[Line, Text]]:
    # Grid lines
    grid_lines = []

    # Axis lines
    grid_lines.append(Line(max_x * LEFT, max_x * RIGHT))  # X line
    grid_lines.append(Line(max_y * UP, max_y * DOWN))  # Y line

    # Tick marks
    for x in range(tick_resolution, ceil(max_x) + 1, tick_resolution):
        grid_lines.append(Line(x * RIGHT + (tick_length / 2) * DOWN, x * RIGHT + (tick_length / 2) * UP))  # X > 0 tick mark
        grid_lines.append(Line(x * LEFT + (tick_length / 2) * DOWN, x * LEFT + (tick_length / 2) * UP))  # X < 0 tick mark

    for y in range(tick_resolution, ceil(max_y) + 1, tick_resolution):
        grid_lines.append(Line(y * UP + (tick_length / 2) * LEFT, y * UP + (tick_length / 2) * RIGHT))  # Y > 0 tick mark
        grid_lines.append(Line(y * DOWN + (tick_length / 2) * LEFT, y * DOWN + (tick_length / 2) * RIGHT))  # Y < 0 tick mark

    # Grouping and setting all the lines up
    grid_lines_vgroup = VGroup(grid_lines)
    faded_color = interpolate_color(config.background_color, WHITE, opacity)
    grid_lines_vgroup.set_color(faded_color)
    grid_lines_vgroup.set_opacity(1)

    # Grid lines
    if do_grid:
        grid_faded_color = interpolate_color(config.background_color, WHITE, opacity * grid_opacity)

        # Vertical grid lines
        for x in range(tick_resolution, ceil(max_x) + 1, tick_resolution):
            grid_lines_vgroup.add(Line(x * RIGHT + max_y * UP, x * RIGHT + max_y * DOWN, stroke_width=grid_line_width, stroke_color=grid_faded_color))
            grid_lines_vgroup.add(Line(x * LEFT + max_y * UP, x * LEFT + max_y * DOWN, stroke_width=grid_line_width, stroke_color=grid_faded_color))

        # Horizontal grid lines
        for y in range(tick_resolution, ceil(max_y) + 1, tick_resolution):
            grid_lines_vgroup.add(Line(y * UP + max_x * LEFT, y * UP + max_x * RIGHT, stroke_width=grid_line_width, stroke_color=grid_faded_color))
            grid_lines_vgroup.add(Line(y * DOWN + max_x * LEFT, y * DOWN + max_x * RIGHT, stroke_width=grid_line_width, stroke_color=grid_faded_color))

    # Label text
    label_text = []

    # X axis labels
    for x in range(label_resolution, ceil(max_x) + 1, label_resolution):
        label_dir = -1 if flip_x_labels else 1

        x_text_a = Text(str(x), font_size=font_size)
        x_text_a.move_to(x * RIGHT + (tick_length / 2 + label_buffer) * label_dir * DOWN, aligned_edge=UP * label_dir)
        label_text.append(x_text_a)

        x_text_b = Text(str(-x), font_size=font_size)
        x_text_b.move_to(x * LEFT + (tick_length / 2 + label_buffer) * label_dir * DOWN, aligned_edge=UP * label_dir)
        label_text.append(x_text_b)

    # Y axis labels
    for y in range(label_resolution, ceil(max_x) + 1, label_resolution):
        label_dir = -1 if flip_y_labels else 1

        y_text_a = Text(str(y), font_size=font_size)
        y_text_a.move_to(y * UP + (tick_length / 2 + label_buffer) * label_dir * RIGHT, aligned_edge=LEFT * label_dir)
        label_text.append(y_text_a)

        y_text_b = Text(str(-y), font_size=font_size)
        y_text_b.move_to(y * DOWN + (tick_length / 2 + label_buffer) * label_dir * RIGHT, aligned_edge=LEFT * label_dir)
        label_text.append(y_text_b)

    # Grouping and setting all the text up
    label_text_vgroup = VGroup(label_text)
    label_text_vgroup.set_opacity(opacity)

    return grid_lines_vgroup, label_text_vgroup


def make_camera():
    pass


def make_mirror(
    mirror_radius: int | float,
    mirror_focal_len: int | float,
    mirror_center: Vector3D = ORIGIN,
    facing_dir: Literal[-1, 1] = 1,
) -> tuple[Arc, Dot, Dot]:
    """
    if facing_dir is 1, the mirror will be facing the right side, otherwise, it'll be facing the left side
    """

    if mirror_radius > 2 * mirror_focal_len:
        raise ValueError(f"mirror_radius {mirror_radius} is too big for mirror_focal_len {mirror_focal_len}")

    angle = np.arcsin(mirror_radius / (mirror_focal_len * 2))

    return [
        Arc(
            radius=mirror_focal_len * 2,
            start_angle=-angle if facing_dir == -1 else PI - angle,
            angle=angle * 2,
            arc_center=mirror_center + facing_dir * mirror_focal_len * 2 * RIGHT,
        ),
        Dot(mirror_center + facing_dir * mirror_focal_len * 2 * RIGHT),
    ]


def make_blocker():
    pass


def make_light_rays():
    # Maybe include the angle ranges + resolution of light rays
    pass


# Scene
class SchlierenSetup(Scene):
    def construct(self):
        # Height and width definitions
        width = config.frame_width
        height = config.frame_height

        max_x = width / 2
        max_y = height / 2

        # print(max_x, max_y)

        # self.embed()

        # -- Draw grid
        self.play(*[Create(item) for item in make_grid(max_x, max_y, 0.5, font_size=16, flip_y_labels=True, do_grid=True)])

        # -- Draw mirror
        self.play(*[Create(item) for item in make_mirror(1, 1)])
