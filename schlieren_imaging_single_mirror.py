from manim import *
from manim_interactive import *
import numpy as np
from manim.typing import Vector3D
from annotated_types import Literal
from math import ceil

# TODO: After making this one, finish the double mirror and 0 mirror setup (0 mirror uses lenses)


class Camera:
    def __init__(
        self,
        body_width: int | float,
        body_height: int | float,
        lens_diameter: int | float,
        lens_length: int | float,
        center_of_body: Vector3D = ORIGIN,
        angle_deg: int | float = 0,
    ) -> None:
        self.body_width = abs(body_width)
        self.body_height = abs(body_height)

        self.lens_diameter = abs(lens_diameter)
        self.lens_length = abs(lens_length)

        self.center_of_body = center_of_body

        self.angle_deg = angle_deg

    def rotate_by_deg(self, deg: int | float) -> None:
        self.angle_deg += deg

    def set_angle_deg(self, deg: int | float) -> None:
        self.angle_deg = deg

    def deg_to_look_at_point(self, point: Vector3D) -> int | float:
        viewing_vector = point - self.center_of_body

        return np.atan2(viewing_vector[1], viewing_vector[0]) / DEGREES

    def look_at_point(self, point: Vector3D) -> None:
        self.angle_deg = self.deg_to_look_at_point(point)

    def move_by(self, vector: Vector3D) -> None:
        self.center_of_body += vector

    def move_to(self, point: Vector3D) -> None:
        self.center_of_body = point

    def align_with_point_to_lens(self, point: Vector3D) -> None:
        dist_from_center = self.body_width / 2 + self.lens_length

        self.center_of_body = point + dist_from_center * (
            np.sin(self.angle_deg * DEGREES) * DOWN + np.cos(self.angle_deg * DEGREES) * LEFT
        )

    def create_camera(
        self, camera_color: ManimColor, lens_color: ManimColor, outline_color: ManimColor = WHITE
    ) -> VGroup[Rectangle]:
        camera_group = VGroup()

        # Camera body rect.
        body = Rectangle(
            width=self.body_width,
            height=self.body_height,
            color=outline_color,
            fill_color=camera_color,
            fill_opacity=1,
        )
        body.move_to(self.center_of_body)
        camera_group.add(body)

        # Camera lens rect.
        lens = Rectangle(
            width=self.lens_length,
            height=self.lens_diameter,
            color=outline_color,
            fill_color=lens_color,
            fill_opacity=1,
        )
        lens.move_to(self.center_of_body)
        lens.shift(RIGHT * (self.lens_length + self.body_width) / 2)
        camera_group.add(lens)

        # Camera rotation
        camera_group.rotate(self.angle_deg * DEGREES, about_point=self.center_of_body)

        return camera_group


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
) -> tuple[VGroup[Line], VGroup[Text]]:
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
            grid_lines_vgroup.add(
                Line(
                    x * RIGHT + max_y * UP,
                    x * RIGHT + max_y * DOWN,
                    stroke_width=grid_line_width,
                    stroke_color=grid_faded_color,
                )
            )
            grid_lines_vgroup.add(
                Line(
                    x * LEFT + max_y * UP,
                    x * LEFT + max_y * DOWN,
                    stroke_width=grid_line_width,
                    stroke_color=grid_faded_color,
                )
            )

        # Horizontal grid lines
        for y in range(tick_resolution, ceil(max_y) + 1, tick_resolution):
            grid_lines_vgroup.add(
                Line(
                    y * UP + max_x * LEFT,
                    y * UP + max_x * RIGHT,
                    stroke_width=grid_line_width,
                    stroke_color=grid_faded_color,
                )
            )
            grid_lines_vgroup.add(
                Line(
                    y * DOWN + max_x * LEFT,
                    y * DOWN + max_x * RIGHT,
                    stroke_width=grid_line_width,
                    stroke_color=grid_faded_color,
                )
            )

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


def make_mirror(
    mirror_radius: int | float,
    mirror_focal_len: int | float,
    mirror_center: Vector3D = ORIGIN,
    facing_dir: Literal[-1, 1] = 1,
) -> tuple[Arc, Dot]:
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


def make_blocker(
    width: int | float,
    height: int | float,
    edge_angle_deg: int | float = 45,  # 0 deg for a flat edge, or higher for a sharper edge
    blocker_color: ManimColor = WHITE,
) -> Polygon:
    point_list = [
        [-width / 2, -height / 2, 0],
        [width / 2, -height / 2, 0],
        [width / 2, height / 2, 0],
        [-width / 2, height / 2 - width * np.tan(edge_angle_deg * DEGREES), 0],
    ]

    return Polygon(*point_list, color=blocker_color, fill_color=blocker_color, fill_opacity=1, stroke_color=WHITE)


def make_light_rays_from_point(
    light_origin: Vector3D,
    mirror: Arc,
    arc_start_alpha: float = 0,
    arc_end_alpha: float = 1,
    num_rays: int = 2,  # Min is 2, throw error if it's less than 2
    light_ray_color: ManimColor = WHITE,
    reverse: bool = False,
    extension_amount: int | float = 0,
    extension_direction: Vector3D = LEFT,
) -> VGroup[Line]:
    if num_rays < 2:
        raise ValueError(f"num_rays have to be greater than or equal to 2, not {num_rays}")

    light_rays = VGroup()

    for alpha in np.linspace(arc_start_alpha, arc_end_alpha, num_rays):
        light_rays.add(Line(light_origin, mirror.point_from_proportion(alpha), color=light_ray_color))

    if extension_amount != 0:
        extended_light_rays = VGroup()

        extension_angle = np.atan2(extension_direction[1], extension_direction[0])  # Radians

        for light_ray in light_rays:
            light_ray_vector = light_ray.get_start() - light_ray.get_end()
            og_len = np.linalg.norm(light_ray_vector)
            light_ray_vector_unit = light_ray_vector / og_len

            light_ray_angle = np.atan2(light_ray_vector[1], light_ray_vector[0])  # Radians

            light_ray_extension_amount = extension_amount / np.cos(light_ray_angle - extension_angle)

            extended_light_rays.add(
                Line(
                    light_ray.get_end(),
                    light_ray.get_end() + light_ray_vector_unit * (og_len + light_ray_extension_amount),
                    color=light_ray_color,
                )
            )

            light_rays = extended_light_rays

    if reverse:
        light_rays = VGroup(*light_rays[::-1])

    return light_rays


def make_light_rays_between_mirrors(
    mirror_a: Arc,
    mirror_b: Arc,
    arc_start_alpha_a: float = 0,
    arc_end_alpha_a: float = 1,
    arc_start_alpha_b: float = 0,
    arc_end_alpha_b: float = 1,
    num_rays: int = 2,  # Min is 2, throw error if it's less than 2
    light_ray_color: ManimColor = WHITE,
    reverse: bool = False,
) -> VGroup[Line]:
    if num_rays < 2:
        raise ValueError(f"num_rays have to be greater than or equal to 2, not {num_rays}")

    light_rays = VGroup()

    for alpha_a, alpha_b in zip(
        np.linspace(arc_start_alpha_a, arc_end_alpha_a, num_rays), np.linspace(arc_start_alpha_b, arc_end_alpha_b, num_rays)
    ):
        light_rays.add(
            Line(mirror_a.point_from_proportion(alpha_a), mirror_b.point_from_proportion(alpha_b), color=light_ray_color)
        )

    if reverse:
        light_rays = VGroup(*light_rays[::-1])

    return light_rays


CAMERA_COLOR = ManimColor("#565656")
BLOCKER_COLOR = ManimColor("#B7B7B7")
LIGHT_COLOR = ManimColor("#FFFF00")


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

        """
        # -- Draw grid
        self.play(*[Create(item) for item in make_grid(max_x, max_y, 0.5, font_size=16, flip_y_labels=True, do_grid=True)])

        # -- Draw mirror
        # mirror, center_of_curvature = make_mirror(1, 1)
        # self.play(*[Create(item) for item in (mirror, center_of_curvature)])

        # -- Draw mirror
        # mirror_a, center_of_curvature = make_mirror(1, 1)
        # self.play(Create(mirror_a))
        # mirror_b, center_of_curvature = make_mirror(1, 1, RIGHT * 3, facing_dir=-1)
        # self.play(Create(mirror_b))

        # -- Draw camera
        # camera = Camera(0.5, 1, 0.5, 0.25, ORIGIN)
        # point = np.array([6, -1, 0])
        # camera.look_at_point(point)
        # self.add(Dot(point))
        # self.add(Line(camera.center_of_body, point))
        # self.add(camera.create_camera(CAMERA_COLOR, CAMERA_COLOR))

        # -- Draw blocker
        # blocker = make_blocker(0.5, 2, -45, BLOCKER_COLOR)
        # blocker.align_to(ORIGIN, UL)
        # self.add(blocker)

        # -- Draw light rays
        # light_rays = make_light_rays_from_point(
        #     [5,0,0],
        #     mirror,
        #     0.1,
        #     0.9,
        #     6,
        #     LIGHT_COLOR,
        #     True,
        # )
        # self.play(Create(light_rays))

        # -- Draw parallel rays
        # light_rays = make_light_rays_between_mirrors(
        #     mirror_a,
        #     mirror_b,
        #     0, 1,
        #     1, 0,
        #     3,
        #     LIGHT_COLOR,
        #     # True
        # )
        # self.play(Create(light_rays))
        """

        # -- Add grid
        # grid, labels = make_grid(max_x, max_y, 0.5, font_size=16, flip_y_labels=True, do_grid=True)
        # self.add(grid)
        # self.add(labels)

        # -- Add mirror
        mirror, center_of_curvature = make_mirror(
            3,
            5.5,
            [6.5, 0, 0],
            -1,
        )
        self.add(mirror)
        # self.add(center_of_curvature)
        center_of_curvature_point = center_of_curvature.get_center()

        # -- Add outgoing light rays
        focus_offset = 0.1
        light_focus_point = center_of_curvature_point + focus_offset * UP
        arc_start = 0.05
        arc_end = 1 - arc_start
        num_rays = 4
        self.add(Dot(light_focus_point, color=LIGHT_COLOR))
        self.add(
            make_light_rays_from_point(
                light_focus_point,
                mirror,
                arc_start,
                arc_end,
                num_rays,
                LIGHT_COLOR,
            )
        )

        # -- Add camera focusing light rays
        camera_focus_point = center_of_curvature_point + focus_offset * DOWN
        dist_from_focal_point = 0.7
        self.add(
            make_light_rays_from_point(
                camera_focus_point,
                mirror,
                arc_start,
                arc_end,
                num_rays,
                light_ray_color=ManimColor("#999900"),
                extension_amount=dist_from_focal_point,
                extension_direction=LEFT,
            )
        )

        # -- Add blocker
        blocker = make_blocker(
            0.2,
            0.4,
            -45,
            BLOCKER_COLOR,
        )
        blocker.align_to(camera_focus_point, UL)
        blocker.shift(0.05 * DOWN)
        self.add(blocker)

        # -- Add camera
        camera = Camera(0.5, 1, 0.5, 0.25, angle_deg=0)
        camera.align_with_point_to_lens(camera_focus_point + dist_from_focal_point * LEFT)
        self.add(camera.create_camera(CAMERA_COLOR, CAMERA_COLOR))

        # -- Remove grid and labels
        # self.remove(grid)
        # self.remove(labels)
