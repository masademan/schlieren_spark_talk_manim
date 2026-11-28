from manim import *
from math import ceil
from manim.typing import Vector3D
from annotated_types import Literal

# Colors
CAMERA_COLOR = ManimColor("#565656")
BLOCKER_COLOR = ManimColor("#B7B7B7")
LIGHT_COLOR_A = ManimColor("#FFFF00")
LIGHT_COLOR_B = ManimColor("#999900")
LENS_COLOR = ManimColor("#A1C5FF")


# Classes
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

    return (
        Arc(
            radius=mirror_focal_len * 2,
            start_angle=-angle if facing_dir == -1 else PI - angle,
            angle=angle * 2,
            arc_center=mirror_center + facing_dir * mirror_focal_len * 2 * RIGHT,
        ),
        Dot(mirror_center + facing_dir * mirror_focal_len * 2 * RIGHT),
    )


def make_lens(
    lens_radius: int | float,
    lens_focal_len: int | float,
    lens_center: Vector3D = ORIGIN,
    lens_color: ManimColor = LENS_COLOR,
    lens_opacity: float = 1,
) -> dict[str, ArcPolygon | tuple[Line, Line] | tuple[Dot, Dot] | Line]:
    lens_arc_angle = np.atan2(lens_radius, lens_focal_len)
    lens_top = lens_center + lens_radius * UP
    lens_bottom = lens_center + lens_radius * DOWN

    lens = ArcPolygon(
        lens_top,
        lens_bottom,
        arc_config=[
            {"angle": lens_arc_angle * 2, "color": WHITE, "stroke_width": 4},
            {"angle": lens_arc_angle * 2, "color": WHITE, "stroke_width": 4},
        ],
        fill_color=lens_color,
        fill_opacity=lens_opacity,
    )

    lens_a = Line(lens_top, lens_bottom, path_arc=lens_arc_angle * 2)
    lens_b = Line(lens_top, lens_bottom, path_arc=-lens_arc_angle * 2)

    return {
        "lens": lens,
        "lens_curved_parts": (lens_a, lens_b),
        "focal_points": (Dot(lens_center + lens_focal_len * LEFT), Dot(lens_center + lens_focal_len * RIGHT)),
        "midline": Line(lens_top, lens_bottom),
        "midpoint": np.array(lens_center),
    }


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


def set_line_length(
    og_line: Line,
    new_length: int | float,
    extend_from_start: bool = True,
    reverse_ends: bool = False,
    line_color: ManimColor | None = WHITE,
) -> Line:
    if line_color is None:
        line_color = og_line.color

    if extend_from_start:
        side_a = og_line.get_start()
        side_b = og_line.get_end()
    else:
        side_a = og_line.get_end()
        side_b = og_line.get_start()

    light_ray_vector = side_a - side_b
    og_len = np.linalg.norm(light_ray_vector)
    light_ray_vector_unit = light_ray_vector / og_len

    if reverse_ends:
        return Line(
            side_b,
            side_b + light_ray_vector_unit * new_length,
            color=line_color,
        )

    else:
        return Line(
            side_b + light_ray_vector_unit * new_length,
            side_b,
            color=line_color,
        )


def extend_line(
    og_line: Line,
    extension_amount: int | float,
    extend_from_start: bool = True,
    reverse_ends: bool = False,
    line_color: ManimColor | None = WHITE,
) -> Line:
    if line_color is None:
        line_color = og_line.color

    if extend_from_start:
        side_a = og_line.get_start()
        side_b = og_line.get_end()
    else:
        side_a = og_line.get_end()
        side_b = og_line.get_start()

    light_ray_vector = side_a - side_b
    og_len = np.linalg.norm(light_ray_vector)
    light_ray_vector_unit = light_ray_vector / og_len

    if reverse_ends:
        return Line(
            side_b,
            side_b + light_ray_vector_unit * (og_len + extension_amount),
            color=line_color,
        )

    else:
        return Line(
            side_b + light_ray_vector_unit * (og_len + extension_amount),
            side_b,
            color=line_color,
        )


def angle_of_line_rad(line: Line, reverse_end: bool = False) -> float:
    if reverse_end:
        line_vector = line.get_start() - line.get_end()
    else:
        line_vector = line.get_end() - line.get_start()

    return np.atan2(line_vector[1], line_vector[0])  # Radians


def angle_of_line_deg(line: Line, reverse_end: bool = False) -> float:
    return angle_of_line_rad(line, reverse_end) / DEGREES


def make_light_rays_from_point(
    light_origin: Vector3D,
    curve: Arc | Line,
    start_alpha: float = 0,
    end_alpha: float = 1,
    num_rays: int = 2,  # Min is 2, throw error if it's less than 2
    light_ray_color: ManimColor = WHITE,
    reverse_line_order: bool = False,
    reverse_line_ends: bool = False,
    extension_amount: int | float = 0,
    extension_direction: Vector3D = LEFT,
) -> VGroup[Line]:
    if num_rays < 2:
        raise ValueError(f"num_rays have to be greater than or equal to 2, not {num_rays}")

    light_rays = VGroup()

    for alpha in np.linspace(start_alpha, end_alpha, num_rays):
        if reverse_line_ends and extension_amount == 0:
            light_rays.add(Line(curve.point_from_proportion(alpha), light_origin, color=light_ray_color))
        else:
            light_rays.add(Line(light_origin, curve.point_from_proportion(alpha), color=light_ray_color))

    if extension_amount != 0:
        extended_light_rays = VGroup()

        extension_angle = np.atan2(extension_direction[1], extension_direction[0])  # Radians

        for light_ray in light_rays:
            light_ray_angle = angle_of_line_rad(light_ray, reverse_end=True)  # Radians

            light_ray_extension_amount = extension_amount / np.cos(light_ray_angle - extension_angle)

            extended_light_rays.add(
                extend_line(
                    light_ray,
                    light_ray_extension_amount,
                    reverse_ends=reverse_line_ends,
                    line_color=light_ray_color,
                )
            )

        light_rays = extended_light_rays

    if reverse_line_order:
        light_rays = VGroup(*light_rays[::-1])

    return light_rays


def make_light_rays_between_curves(
    curve_a: Arc | Line,
    curve_b: Arc | Line,
    start_alpha_a: float = 0,
    end_alpha_a: float = 1,
    start_alpha_b: float = 0,
    end_alpha_b: float = 1,
    num_rays: int = 2,  # Min is 2, throw error if it's less than 2
    light_ray_color: ManimColor = WHITE,
    reverse: bool = False,
) -> VGroup[Line]:
    if num_rays < 2:
        raise ValueError(f"num_rays have to be greater than or equal to 2, not {num_rays}")

    light_rays = VGroup()

    for alpha_a, alpha_b in zip(
        np.linspace(start_alpha_a, end_alpha_a, num_rays), np.linspace(start_alpha_b, end_alpha_b, num_rays)
    ):
        light_rays.add(
            Line(curve_a.point_from_proportion(alpha_a), curve_b.point_from_proportion(alpha_b), color=light_ray_color)
        )

    if reverse:
        light_rays = VGroup(*light_rays[::-1])

    return light_rays


def make_air_pocket(
    pocket_center: Vector3D,
    pocket_width: int | float,
    pocket_height: int | float,
    top_bottom_curve: int | float,
    side_curve: int | float,
    pocket_color: ManimColor = WHITE,
    pocket_opacity: float = 1,
) -> ArcPolygon:
    p1 = pocket_center + pocket_width / 2 * LEFT + pocket_height / 2 * UP  # UL
    p2 = pocket_center + pocket_width / 2 * RIGHT + pocket_height / 2 * UP  # UR
    p3 = pocket_center + pocket_width / 2 * RIGHT + pocket_height / 2 * DOWN  # DR
    p4 = pocket_center + pocket_width / 2 * LEFT + pocket_height / 2 * DOWN  # DL

    air_pocket = ArcPolygon(
        p1,
        p2,
        p3,
        p4,
        arc_config=[
            {"angle": -top_bottom_curve * DEGREES, "color": WHITE, "stroke_width": 4},
            {"angle": -side_curve * DEGREES, "color": WHITE, "stroke_width": 4},
            {"angle": -top_bottom_curve * DEGREES, "color": WHITE, "stroke_width": 4},
            {"angle": -side_curve * DEGREES, "color": WHITE, "stroke_width": 4},
        ],
        fill_color=pocket_color,
        fill_opacity=pocket_opacity,
    )

    return air_pocket


def point_on_arc(
    center: np.ndarray,
    radius: int | float,
    arc_start_point: np.ndarray,
    theta: float,
    point: np.ndarray,
) -> bool:
    OP = point - center
    OP_len = np.linalg.norm(OP)

    if not np.isclose(OP_len - radius, 0):
        return False

    arc_start_angle_rad = np.atan2(arc_start_point[1] - center[1], arc_start_point[0] - center[0])
    point_angle_rad = np.atan2(point[1] - center[1], point[0] - center[0])

    start_to_point_angle_diff_rad = ((point_angle_rad - arc_start_angle_rad) * np.sign(theta)) % TAU

    return start_to_point_angle_diff_rad <= abs(theta) + 1e-6


def point_on_line(line: Line, point: np.ndarray) -> bool:
    A = line.get_start()
    B = line.get_end()

    zero_vector = np.zeros_like(A)

    if np.allclose(A - B, zero_vector):
        return False

    if np.allclose(A - point, zero_vector) or np.allclose(B - point, zero_vector):
        return True

    AP = point - A
    AB = B - A

    AP_len = np.linalg.norm(AP)
    AB_len = np.linalg.norm(AB)

    if AP_len > AB_len:
        return False

    cos_theta = np.dot(AP, AB) / (AP_len * AB_len)
    return bool(np.isclose(cos_theta, 1))


def intersection_between_line_and_curve(
    line: Line, curve: Line | Arc
) -> list[Vector3D]:  # Works for both Line(path_arc=...) and ArcBetweenPoints (from ArcPolygon.arcs)
    if isinstance(curve, Line):
        theta = getattr(curve, "path_arc", 0) or 0
    elif isinstance(curve, Arc):
        theta = getattr(curve, "angle", 0) or 0

    line_start = line.get_start()
    line_end = line.get_end()
    line_vector = line_end - line_start
    curve_start = curve.get_start()
    curve_end = curve.get_end()

    # Case 1: The side has zero curvature (straight segment)
    if np.isclose(theta, 0):
        # 2D segment-segment intersection using cross products
        r = line_vector[:2]
        s = (curve_end - curve_start)[:2]
        rxs = r[0] * s[1] - r[1] * s[0]
        if np.isclose(rxs, 0):
            return []
        qp = (curve_start - line_start)[:2]
        t = (qp[0] * s[1] - qp[1] * s[0]) / rxs
        u = (qp[0] * r[1] - qp[1] * r[0]) / rxs

        if 0 <= t <= 1 and 0 <= u <= 1:
            return [line_start + t * line_vector]
        return []

    # Case 2: Non-zero path_arc -> reconstruct circle center C and radius R
    chord = curve_end - curve_start
    chord_len = np.linalg.norm(chord)

    if np.isclose(chord_len, 0):
        return []

    chord_midpoint = (curve_start + curve_end) / 2
    perpendicular_to_chord = np.array([-chord[1], chord[0], 0]) / chord_len
    RADIUS = chord_len / (2 * np.sin(abs(theta) / 2))
    CENTER = chord_midpoint + perpendicular_to_chord * (np.cos(theta / 2) * RADIUS) * np.sign(theta)

    full_circle_intersections = []

    if np.isclose(line_start[0], line_end[0]):  # A vertical line
        discriminant = 4 * (RADIUS**2 - (line_start[0] - CENTER[0]) ** 2)

        if np.isclose(discriminant, 0):  # discriminant = 0 ; 1 intersection
            full_circle_intersections.append(np.array([line_start[0], CENTER[1], 0]))
        elif discriminant < 0:  # discriminant < 0 ; 0 intersections
            return []
        else:  # discriminant > 0 ; 2 intersections
            offset = np.sqrt(discriminant / 4)
            full_circle_intersections.append(np.array([line_start[0], CENTER[1] + offset, 0]))
            full_circle_intersections.append(np.array([line_start[0], CENTER[1] - offset, 0]))

    else:  # A non-vertical line
        m = line_vector[1] / line_vector[0]
        b = line_start[1] - m * line_start[0]

        A = 1 + m**2
        B = 2 * (m * (b - CENTER[1]) - CENTER[0])
        C = CENTER[0] ** 2 + (b - CENTER[1]) ** 2 - RADIUS**2

        discriminant = B**2 - 4 * A * C

        if np.isclose(discriminant, 0):  # discriminant = 0 ; 1 intersection
            x = -B / (2 * A)
            y = m * x + b

            full_circle_intersections.append(np.array([x, y, 0]))
        elif discriminant < 0:  # discriminant < 0 ; 0 intersections
            return []
        else:  # discriminant > 0 ; 2 intersections
            offset = np.sqrt(discriminant)

            x1, x2 = (-B + offset) / (2 * A), (-B - offset) / (2 * A)
            y1, y2 = m * x1 + b, m * x2 + b

            full_circle_intersections.append(np.array([x1, y1, 0]))
            full_circle_intersections.append(np.array([x2, y2, 0]))

    # Check if the intersections are valid
    valid_intersections = []

    for intersection in full_circle_intersections:
        # Lies on the arc
        if not point_on_arc(CENTER, RADIUS, curve_start, theta, intersection):
            continue

        # Lies on the line segment
        if not point_on_line(line, intersection):
            continue

        valid_intersections.append(intersection)

    return valid_intersections


def make_line(
    length: int | float,
    angle_deg: int | float,
    start_point: Vector3D = ORIGIN,
    color: ManimColor = WHITE,
) -> Line:
    line_vector = length * np.array([np.cos(angle_deg * DEGREES), np.sin(angle_deg * DEGREES), 0])
    return Line(start_point, start_point + line_vector, color=color)


def get_the_edges_of_a_polygon(poly: Polygon) -> list[Line]:
    vertices = poly.get_vertices()

    return [Line(vertices[i], vertices[(i + 1) % len(vertices)]) for i in range(len(vertices))]


def trim_line(
    og_line: Line,
    trimming_point: Vector3D,
) -> Line:
    return Line(og_line.get_start(), trimming_point, color=og_line.get_color())


def trim_line_from_polygon(
    og_line: Line,
    polygon: Polygon,
) -> Line:
    new_line = og_line.copy()

    for line in get_the_edges_of_a_polygon(polygon):
        intersection = intersection_between_line_and_curve(new_line, line)

        if len(intersection) == 0:
            continue

        new_line = trim_line(new_line, intersection[0])

    return new_line


def angle_deg_in_left_half(angle: int | float) -> bool:
    return 90 < angle or angle < -90


def angle_deg_in_right_half(angle: int | float) -> bool:
    return -90 < angle < 90


def bend_line(
    og_line: Line,
    bending_point: Vector3D,
    angle_change_deg: int | float,
    bend_type: Literal["preserve_length", "preserve_ending_x"] = "preserve_length",
) -> tuple[Line, Line]:
    line_a = trim_line(og_line, bending_point)
    og_angle = angle_of_line_deg(og_line)
    new_angle = og_angle + angle_change_deg

    og_len = og_line.get_length()
    a_len = line_a.get_length()
    leftover_len = og_len - a_len

    if bend_type == "preserve_ending_x":
        # Check if the angle is valid
        if not (
            (angle_deg_in_left_half(og_angle) and angle_deg_in_left_half(new_angle))
            or (angle_deg_in_right_half(og_angle) and angle_deg_in_right_half(new_angle))
        ):
            bend_type = "preserve_length"
        else:
            x_change = np.cos(og_angle * DEGREES) * leftover_len
            new_len = x_change / np.cos(new_angle * DEGREES)

            line_b = make_line(new_len, new_angle, bending_point, og_line.get_color())

    if bend_type == "preserve_length":
        line_b = make_line(leftover_len, new_angle, bending_point, og_line.get_color())
    elif bend_type != "preserve_ending_x":
        raise ValueError(f"unknown bend_type: '{bend_type}'")

    return line_a, line_b


def make_air_refracted_rays(
    og_rays: VGroup[Line],
    air_pocket: ArcPolygon,
    angle_deg_changes: list[int | float],
    blocker: Polygon | None = None,
) -> VGroup[Line | VGroup[Line]]:
    new_rays = VGroup()

    change_idx = 0

    for og_ray in og_rays:
        first_intersections = intersection_between_line_and_curve(og_ray, air_pocket.arcs[1])

        if len(first_intersections) == 0:
            new_rays.add(og_ray)
            continue

        # Make new ray
        new_ray = VGroup()

        # Trim ray + Extend with an angle
        if change_idx == len(angle_deg_changes):
            raise IndexError("not enough angle_deg_changes for the number of intersections")

        angle_change = angle_deg_changes[change_idx]
        change_idx += 1

        new_ray_a, new_ray_b = bend_line(og_ray, first_intersections[0], angle_change, bend_type="preserve_ending_x")
        new_ray.add(new_ray_a)

        second_intersections = intersection_between_line_and_curve(new_ray_b, air_pocket.arcs[3])

        if len(second_intersections) == 0:
            new_ray.add(new_ray_b)
            new_rays.add(new_ray)
            continue

        # Extend out of the pocket
        new_ray_b_a, new_ray_b_b = bend_line(
            new_ray_b, second_intersections[0], -angle_change, bend_type="preserve_ending_x"
        )

        if blocker is not None:
            new_ray_b_b = trim_line_from_polygon(new_ray_b_b, blocker)

        new_ray.add(new_ray_b_a)
        new_ray.add(new_ray_b_b)
        new_rays.add(new_ray)

    return new_rays


def make_ray_creating_animation(rays: VGroup[Line | VGroup[Line]]) -> LaggedStart:
    return LaggedStart(*[Create(ray) for ray in rays], lag_ratio=0)


def reverse_line_directions(line: Line | VGroup, reverse_submobjects: bool = True) -> None:  # In place
    if isinstance(line, Line):
        line.reverse_direction()
    elif isinstance(line, VGroup):
        if reverse_submobjects:
            line.submobjects.reverse()

        for sub_line in line:
            reverse_line_directions(sub_line)
    else:
        raise TypeError(f"line is not a Line or VGroup, but a '{type(line).__name__}'")


def make_ray_uncreating_animation(rays: VGroup[Line | VGroup[Line]]) -> LaggedStart:
    return LaggedStart(*[Uncreate(ray) for ray in rays], lag_ratio=0)


def set_group_z_index(group: VGroup, z_index: int):
    group.z_index = z_index
    for submob in group.family_members_with_points():
        submob.z_index = z_index
    return group
