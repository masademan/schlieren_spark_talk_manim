from manim import *
from manim_interactive import *
import numpy as np
from annotated_types import Literal

# Divided by 10^6
REFRACTIVE_INDICES = {
    "vacuum": 1000000,
    "helium": 1000036,
    "air_100c": 1000214,
    "air_40c": 1000255,
    "air_22c": 1000271,
    "air_stp": 1000293,
    "CO2": 1000450,
    "water": 1333000,
    "glass": 1520000,
    "titanium_dioxide": 2700000,
    "diamond": 2420000,
}

GLASS_COLOR = ManimColor.from_rgb((161, 197, 255))
LIGHT_COLOR = ManimColor.from_rgb((255, 255, 0))

LIGHT_LINE_KWARGS = {"stroke_color": LIGHT_COLOR, "stroke_width": 4, "stroke_opacity": 1}


# Helpers
def get_refraction_angle_deg_snells_law(incident_angle_deg: int | float, material_a: str, material_b: str) -> float:
    return (
        np.arcsin(REFRACTIVE_INDICES[material_a] * np.sin(incident_angle_deg * DEGREES) / REFRACTIVE_INDICES[material_b])
        * 180
        / np.pi
    )


def get_refracted_light_wavelength(incident_wavelength, material_a: str, material_b: str) -> float:
    return incident_wavelength * REFRACTIVE_INDICES[material_a] / REFRACTIVE_INDICES[material_b]


def create_refracted_light_line(
    incident_angle_deg: int | float, material_a: str, material_b: str, screen_height: int | float, interface_y: int | float
) -> VGroup[Line]:
    max_y_up = screen_height / 2 - interface_y
    max_y_down = screen_height / 2 + interface_y

    light_line_a = Line(
        LEFT * np.tan(incident_angle_deg * DEGREES) * max_y_up + UP * max_y_up + interface_y * UP,
        interface_y * UP,
        **LIGHT_LINE_KWARGS,
    )

    light_line_b = Line(
        interface_y * UP,
        RIGHT
        * np.tan(get_refraction_angle_deg_snells_law(incident_angle_deg, material_a, material_b) * DEGREES)
        * max_y_down
        + DOWN * max_y_down
        + interface_y * UP,
        **LIGHT_LINE_KWARGS,
    )

    return VGroup(light_line_a, light_line_b)


def create_centered_line(
    center: np.ndarray,
    angle_from_horizontal_deg: int | float,
    wave_width: int | float,
    cutoff_dir: int = Literal[-1, 1],
    cutoff_y: float = 0,
) -> tuple[VGroup[Line] | None, bool]:
    vert_amount = np.sin(angle_from_horizontal_deg * DEGREES) * wave_width / 2 * UP
    horiz_amount = np.cos(angle_from_horizontal_deg * DEGREES) * wave_width / 2 * RIGHT

    cutoff_dist = center[1] - cutoff_y
    cutoff_intersection = center + cutoff_dist * DOWN + cutoff_dist / np.tan(angle_from_horizontal_deg * DEGREES) * LEFT

    upper_tip = center + vert_amount + horiz_amount
    lower_tip = center - vert_amount - horiz_amount

    if cutoff_dir == 1 and (center + cutoff_dir * vert_amount)[1] <= cutoff_y:
        return None, False
    if cutoff_dir == -1 and (center + cutoff_dir * vert_amount)[1] >= cutoff_y:
        return None, False

    if cutoff_dir == 1:
        # Draw above the cutoff
        if center[1] > cutoff_y:
            # Center above cutoff
            line_a = Line(center, lower_tip if lower_tip[1] > cutoff_y else cutoff_intersection, **LIGHT_LINE_KWARGS)
            line_b = Line(center, upper_tip, **LIGHT_LINE_KWARGS)

            return VGroup(line_a, line_b), lower_tip[1] <= cutoff_y

        elif center[1] < cutoff_y:
            # Center below cutoff
            line_a = Line(cutoff_intersection, upper_tip, **LIGHT_LINE_KWARGS)

            return VGroup(line_a), True

        elif center[1] == cutoff_y:
            # Center on cutoff
            line_a = Line(center, upper_tip, **LIGHT_LINE_KWARGS)

            return VGroup(line_a), True
    else:
        # Draw below the cutoff
        if center[1] > cutoff_y:
            # Center above cutoff
            line_a = Line(cutoff_intersection, lower_tip, **LIGHT_LINE_KWARGS)

            return VGroup(line_a), True

        elif center[1] < cutoff_y:
            # Center below cutoff
            line_a = Line(center, upper_tip if upper_tip[1] < cutoff_y else cutoff_intersection, **LIGHT_LINE_KWARGS)
            line_b = Line(center, lower_tip, **LIGHT_LINE_KWARGS)

            return VGroup(line_a, line_b), upper_tip[1] >= cutoff_y

        elif center[1] == cutoff_y:
            # Center on cutoff
            line_a = Line(center, lower_tip, **LIGHT_LINE_KWARGS)

            return VGroup(line_a), True


def get_max_wave_dist(
    interface_y: float, angle_of_line_deg: int | float, screen_height: int | float, length: float = 2, dir: int = 1
) -> float:
    max_y = screen_height / 2 - interface_y * dir
    extra_y = np.sin(angle_of_line_deg * DEGREES) * length / 2
    true_max_y = max_y + extra_y

    max_x = np.tan(angle_of_line_deg * DEGREES) * true_max_y

    return np.sqrt(true_max_y**2 + max_x**2)


def create_light_waves_(
    start_point: np.ndarray,
    incident_angle_deg: int | float,
    refraction_angle_deg: int | float,
    screen_height: int | float,
    incident_wavelength: float = 1,
    refraction_wavelength: float = 1,
    wave_width: float = 2,
    interface_y: float = 0,
    offset: float = 0,
    b_wave_start: float | None = None,
    draw_b: bool = True,
) -> VGroup[VGroup[Line]] | float:
    waves: list[VGroup[Line]] = []

    max_dist_a = get_max_wave_dist(interface_y, incident_angle_deg, screen_height, wave_width, dir=1)

    # Waves from A
    wave_a_intersected_cutoff = []
    a_vector = np.sin(incident_angle_deg * DEGREES) * LEFT + np.cos(incident_angle_deg * DEGREES) * UP
    epsilon = 0.001
    a_wave_start = (
        np.tan(incident_angle_deg * DEGREES) * (wave_width / 2 - epsilon / np.sin(incident_angle_deg * DEGREES))
        + (-offset) % incident_wavelength
    )
    for dist_a in np.arange(
        a_wave_start,
        max_dist_a,
        incident_wavelength,
    ):
        line_vgroup, intersected_cutoff = create_centered_line(
            start_point + dist_a * a_vector, incident_angle_deg, wave_width, 1, interface_y
        )

        if line_vgroup == None:
            continue

        waves.append(line_vgroup)
        wave_a_intersected_cutoff.append(intersected_cutoff)

    waves.reverse()
    wave_a_intersected_cutoff.reverse()

    for dist_a in np.arange(
        a_wave_start - incident_wavelength,
        -a_wave_start,
        -incident_wavelength,
    ):
        line_vgroup, intersected_cutoff = create_centered_line(
            start_point + dist_a * a_vector, incident_angle_deg, wave_width, 1, interface_y
        )

        if line_vgroup == None:
            continue

        waves.append(line_vgroup)
        wave_a_intersected_cutoff.append(intersected_cutoff)

    b_wave_start_og = b_wave_start
    if b_wave_start == None:
        # Get cutoff intersection of the earliest wave A
        wave_a_idx = wave_a_intersected_cutoff.index(True)
        wave_a_intersection = None
        for line in waves[wave_a_idx]:
            for point in [line.get_start(), line.get_end()]:
                if point[1] == interface_y:
                    wave_a_intersection = point
                    break
            if type(wave_a_intersection).__name__ != "NoneType":
                break

            # waves.append(Dot(wave_a_intersection, radius=0.1))

        # Get starting of the first wave B
        b_wave_vector = np.sin(refraction_angle_deg * DEGREES) * UP + np.cos(refraction_angle_deg * DEGREES) * RIGHT
        b_wave_center = wave_a_intersection - wave_a_intersection[0] * np.cos(refraction_angle_deg * DEGREES) * b_wave_vector

        b_wave_start = -np.linalg.norm(b_wave_center - interface_y * UP)

        # print(wave_a_intersection, b_wave_center)
        # waves.append(Dot(b_wave_center, radius=0.1))

    # Waves from B
    if draw_b:
        b_vector = np.sin(refraction_angle_deg * DEGREES) * RIGHT + np.cos(refraction_angle_deg * DEGREES) * DOWN
        wave_width_b = wave_width * np.cos(refraction_angle_deg * DEGREES) / np.cos(incident_angle_deg * DEGREES)
        max_dist_b = get_max_wave_dist(interface_y, refraction_angle_deg, screen_height, wave_width_b, dir=-1)
        for dist_b in np.arange(
            b_wave_start
            + (offset % incident_wavelength) * np.sin(refraction_angle_deg * DEGREES) / np.sin(incident_angle_deg * DEGREES),
            max_dist_b,
            refraction_wavelength,
        ):
            line_vgroup, _ = create_centered_line(
                start_point + dist_b * b_vector, refraction_angle_deg, wave_width_b, -1, interface_y
            )

            if line_vgroup == None:
                continue

            waves.append(line_vgroup)

    if b_wave_start_og == None:
        new_b_wave_start = b_wave_start
        for furthest_b_wave_start in np.arange(
            b_wave_start,
            -np.tan(refraction_angle_deg * DEGREES) * wave_width / 2,
            -refraction_wavelength,
        ):
            new_b_wave_start = furthest_b_wave_start
        return new_b_wave_start
    return VGroup(waves)


def create_light_waves(
    incident_angle_deg: int | float,
    refraction_angle_deg: int | float,
    screen_height: int | float,
    incident_wavelength: float = 1,
    refraction_wavelength: float = 1,
    wave_width: float = 2,
    interface_y: float = 0,
    offset: float = 0,
) -> VGroup[VGroup[Line]] | float:
    b_wave_start = create_light_waves_(
        interface_y * UP,
        incident_angle_deg,
        refraction_angle_deg,
        screen_height,
        incident_wavelength,
        refraction_wavelength,
        wave_width,
        interface_y,
        offset=0,
        b_wave_start=None,
        draw_b=False,
    )

    return create_light_waves_(
        interface_y * UP,
        incident_angle_deg,
        refraction_angle_deg,
        screen_height,
        incident_wavelength,
        refraction_wavelength,
        wave_width,
        interface_y,
        offset,
        b_wave_start,
    )


def create_animated_light_lines(
    incident_angle_deg: int | float, material_a: str, material_b: str, screen_height: int | float, interface_y: int | float
) -> tuple[ValueTracker, VGroup[Line]]:
    angle_i = ValueTracker(incident_angle_deg)

    refracted_light_line = always_redraw(
        lambda angle_i=angle_i, material_a=material_a, material_b=material_b, screen_height=screen_height, interface_y=interface_y: create_refracted_light_line(
            angle_i.get_value(), material_a, material_b, screen_height, interface_y
        )
    )

    return angle_i, refracted_light_line


def create_animated_light_waves(
    incident_angle_deg: int | float,
    material_a: str,
    material_b: str,
    incident_wavelength: float,
    screen_height: int | float,
    wave_width: float = 2,
    interface_y: float = 0,
) -> tuple[ValueTracker, ValueTracker, VGroup[VGroup[Line]]]:
    offset = ValueTracker(0)
    angle_i = ValueTracker(incident_angle_deg)

    light_waves = always_redraw(
        lambda angle_i=angle_i, height=screen_height, lambda_i=incident_wavelength, wave_width=wave_width, interface_y=interface_y, offset=offset, material_a=material_a, material_b=material_b: create_light_waves(
            angle_i.get_value(),
            get_refraction_angle_deg_snells_law(angle_i.get_value(), material_a, material_b),
            height,
            lambda_i,
            get_refracted_light_wavelength(lambda_i, material_a, material_b),
            wave_width,
            interface_y=interface_y,
            offset=offset.get_value(),
        )
    )

    return offset, angle_i, light_waves


def format_material(material: str) -> str:
    # Remove _
    spaced_text = " ".join(material.split("_"))

    # Uppercase the first letter
    uppercased_text = spaced_text[0].upper() + spaced_text[1:]

    # Add refractive index
    index_text = uppercased_text + f"\n{REFRACTIVE_INDICES[material]/1_000_000:.2f}"

    return index_text


def create_material_text(
    material_a: str,
    material_b: str,
    max_x: int | float,
    max_y: int | float,
    interface_y: int | float,
    buffer: int | float,
) -> tuple[Text, Text]:
    text_a = format_material(material_a)
    text_b = format_material(material_b)

    material_text_a = Text(text_a, font_size=40)
    material_text_a.align_to(max_x * RIGHT + max_y * UP + abs(buffer) * (LEFT + DOWN), UR)

    material_text_b = Text(text_b, font_size=40)
    material_text_b.align_to(max_x * RIGHT + interface_y * UP + abs(buffer) * (LEFT + DOWN), UR)

    return material_text_a, material_text_b


def switch_material_and_text_pos(
    material_a: str,
    material_b: str,
    refractive_material: VGroup,
    material_text_a: Text,
    material_text_b: Text,
    max_x: int | float,
    max_y: int | float,
    interface_y: int | float,
    buffer: int | float,
) -> list[Animation]:
    animations = []

    if REFRACTIVE_INDICES[material_a] > REFRACTIVE_INDICES[material_b]:
        animations.append(refractive_material.animate.align_to(max_x * LEFT + interface_y * UP, UL))
        animations.append(material_text_a.animate.align_to(max_x * RIGHT + max_y * UP + abs(buffer) * (LEFT + DOWN), UR))
        animations.append(
            material_text_b.animate.align_to(max_x * RIGHT + interface_y * UP + abs(buffer) * (LEFT + DOWN), UR)
        )
    else:
        animations.append(refractive_material.animate.align_to(max_x * LEFT + interface_y * UP, DL))
        animations.append(
            material_text_a.animate.align_to(max_x * RIGHT + interface_y * UP + abs(buffer) * (LEFT + DOWN), UR)
        )
        animations.append(material_text_b.animate.align_to(max_x * RIGHT + max_y * UP + abs(buffer) * (LEFT + DOWN), UR))

    return animations


rate_exponent = 1.25
def rate_func_ramp_up(t: float) -> float:
    # return t
    return t**rate_exponent
    # return smooth(t / 2) * 2


def rate_func_ramp_down(t: float) -> float:
    # return t
    return 1 - rate_func_ramp_up(1 - t)
    # return smooth((t + 1) / 2) * 2 - 1


# Scene
class Refraction(Scene):
    def construct(self):
        # Height and width definitions
        width = config.frame_width
        height = config.frame_height

        max_x = width / 2
        max_y = height / 2

        interface_y = 0

        # Setting up background
        medium_separator_top = Line(
            LEFT * max_x + interface_y * UP,
            RIGHT * max_x + interface_y * UP,
            stroke_width=2,
            stroke_opacity=1,
        )

        medium_separator_bottom = Line(
            LEFT * max_x + max_y * DOWN,
            RIGHT * max_x + max_y * DOWN,
            stroke_width=2,
            stroke_opacity=1,
        )

        refractive_material_body = Rectangle(
            color=GLASS_COLOR,
            fill_color=GLASS_COLOR,
            fill_opacity=0.6,
            stroke_opacity=0,
            width=width,
            height=max_y + interface_y,
        )
        refractive_material_body.align_to(medium_separator_top.get_start(), UL)

        refractive_material = VGroup(medium_separator_top, refractive_material_body, medium_separator_bottom)

        """
        # -- Creating background
        MATERIAL_TYPE_A = "vacuum"
        MATERIAL_TYPE_B = "glass"

        # MATERIAL_TYPE_A = "vacuum"
        # MATERIAL_TYPE_B = "titanium_dioxide"

        # MATERIAL_TYPE_A = "air_stp"
        # MATERIAL_TYPE_B = "glass"

        # MATERIAL_TYPE_A = "air_stp"
        # MATERIAL_TYPE_B = "air_22c"

        # MATERIAL_TYPE_A = "air_stp"
        # MATERIAL_TYPE_B = "air_40c"

        # MATERIAL_TYPE_A = "air_stp"
        # MATERIAL_TYPE_B = "air_100c"

        # MATERIAL_TYPE_A = "air_22c"
        # MATERIAL_TYPE_B = "air_100c"

        # MATERIAL_TYPE_A = "air_22c"
        # MATERIAL_TYPE_B = "air_40c"

        # MATERIAL_TYPE_B = "vacuum"
        # MATERIAL_TYPE_A = "titanium_dioxide"

        # MATERIAL_TYPE_B = "air_stp"
        # MATERIAL_TYPE_A = "glass"

        # MATERIAL_TYPE_B = "vacuum"
        # MATERIAL_TYPE_A = "glass"

        if REFRACTIVE_INDICES[MATERIAL_TYPE_A] <= REFRACTIVE_INDICES[MATERIAL_TYPE_B]:
            refractive_material.align_to(max_x * LEFT + interface_y * UP, UL)
        else:
            refractive_material.align_to(max_x * LEFT + interface_y * UP, DL)
        self.add(refractive_material)

        INCIDENT_ANGLE = 10

        # -- Draw material text
        material_text_a, material_text_b = create_material_text(
            MATERIAL_TYPE_A, MATERIAL_TYPE_B, max_x, max_y, interface_y, buffer=0.25
        )
        self.play(Write(material_text_a), Write(material_text_b))

        # -- Switch materials
        self.play(
            *switch_material_and_text_pos(
                MATERIAL_TYPE_A,
                MATERIAL_TYPE_B,
                refractive_material,
                material_text_a,
                material_text_b,
                max_x,
                max_y,
                interface_y,
                0.25,
            )
        )

        # -- Draw light waves
        WAVE_WIDTH = 1

        INCIDENT_WAVELENGTH = 0.5

        offset, angle_i_wave, light_waves = create_animated_light_waves(
            INCIDENT_ANGLE, MATERIAL_TYPE_A, MATERIAL_TYPE_B, INCIDENT_WAVELENGTH, height, WAVE_WIDTH, interface_y
        )
        self.play(Create(light_waves))

        # -- Animate movement
        self.play(offset.animate.set_value(10), run_time=5, rate_func=linear)
        self.play(offset.animate.set_value(30), angle_i_wave.animate.set_value(75), run_time=8, rate_func=linear)
        # self.play(angle_i.animate.set_value(75))

        # -- Uncreate waves and create light line
        angle_i_line, light_line = create_animated_light_lines(
            angle_i_wave.get_value(), MATERIAL_TYPE_A, MATERIAL_TYPE_B, height, interface_y
        )
        # self.play(Create(light_line), rate_func=linear)
        self.play(Create(light_line), Uncreate(light_waves), rate_func=linear)

        # -- Animate light line
        self.play(angle_i_line.animate.set_value(-30), run_time=5)
        self.play(angle_i_line.animate.set_value(45), run_time=5)
        """

        # self.embed()

        # -- Creating background
        MATERIAL_TYPE_A = "vacuum"
        MATERIAL_TYPE_B = "glass"

        if REFRACTIVE_INDICES[MATERIAL_TYPE_A] <= REFRACTIVE_INDICES[MATERIAL_TYPE_B]:
            refractive_material.align_to(max_x * LEFT + interface_y * UP, UL)
        else:
            refractive_material.align_to(max_x * LEFT + interface_y * UP, DL)
        self.add(refractive_material)

        # -- Creating text
        self.wait(2)  # Edit later to fit speaking rate
        material_text_a, material_text_b = create_material_text(
            MATERIAL_TYPE_A, MATERIAL_TYPE_B, max_x, max_y, interface_y, buffer=0.25
        )
        self.play(Write(material_text_a), Write(material_text_b), run_time=2.5)

        # -- Draw light waves A
        self.wait(2)  # Edit later to fit speaking rate
        INCIDENT_ANGLE = 20
        WAVE_WIDTH = 1
        INCIDENT_WAVELENGTH = 0.5

        offset_a, angle_i_wave_a, light_waves_a = create_animated_light_waves(
            INCIDENT_ANGLE, MATERIAL_TYPE_A, MATERIAL_TYPE_B, INCIDENT_WAVELENGTH, height, WAVE_WIDTH, interface_y
        )
        self.play(Create(light_waves_a), rate_func=linear)

        # -- Animate light waves A pt. 1
        self.wait(2)  # Edit later to fit speaking rate
        self.play(offset_a.animate(run_time=7, rate_func=rate_func_ramp_up).set_value(8))

        # -- Animate light waves A pt. 2
        self.play(
            offset_a.animate(run_time=10, rate_func=rate_func_ramp_down).set_value(19.5),
            angle_i_wave_a.animate(run_time=6).set_value(80),
        )

        # -- Uncreate light waves A
        self.wait(2)  # Edit later to fit speaking rate
        self.play(Uncreate(light_waves_a), rate_func=linear)

        # -- Swap materials
        self.play(
            *switch_material_and_text_pos(
                MATERIAL_TYPE_A,
                MATERIAL_TYPE_B,
                refractive_material,
                material_text_a,
                material_text_b,
                max_x,
                max_y,
                interface_y,
                0.25,
            )
        )
        MATERIAL_TYPE_A, MATERIAL_TYPE_B = MATERIAL_TYPE_B, MATERIAL_TYPE_A

        # -- Draw light waves B
        offset_b, angle_i_wave_b, light_waves_b = create_animated_light_waves(
            INCIDENT_ANGLE, MATERIAL_TYPE_A, MATERIAL_TYPE_B, INCIDENT_WAVELENGTH, height, WAVE_WIDTH, interface_y
        )
        self.play(Create(light_waves_b), rate_func=linear)

        # -- Animate light waves B pt. 1
        self.wait(2)  # Edit later to fit speaking rate
        self.play(offset_b.animate(run_time=7, rate_func=rate_func_ramp_up).set_value(8))

        # -- Animate light waves B pt. 2
        self.play(
            offset_b.animate(run_time=10, rate_func=rate_func_ramp_down).set_value(19.5),
            angle_i_wave_b.animate(run_time=2).set_value(39),
        )

        # -- Uncreate light waves B and Create light line B
        self.wait(1)  # Edit later to fit speaking rate
        angle_i_line_b, light_line_b = create_animated_light_lines(
            angle_i_wave_b.get_value(), MATERIAL_TYPE_A, MATERIAL_TYPE_B, height, interface_y
        )
        self.play(Uncreate(light_waves_b), Create(light_line_b), rate_func=linear)

        # -- Animate light line B
        self.wait(2)  # Edit later to fit speaking rate
        self.play(angle_i_line_b.animate.set_value(-25), run_time=4)
        self.play(angle_i_line_b.animate.set_value(20), run_time=4)

        # -- Uncreate light line B
        light_line_b.clear_updaters()
        self.play(
            LaggedStart(*[Uncreate(line, rate_func=linear) for line in reversed(light_line_b)], run_time=1, lag_ratio=1),
            rate_func=linear,
        )

        # -- Swap materials
        self.play(
            *switch_material_and_text_pos(
                MATERIAL_TYPE_A,
                MATERIAL_TYPE_B,
                refractive_material,
                material_text_a,
                material_text_b,
                max_x,
                max_y,
                interface_y,
                0.25,
            )
        )
        MATERIAL_TYPE_A, MATERIAL_TYPE_B = MATERIAL_TYPE_B, MATERIAL_TYPE_A

        # -- Create light line A
        angle_i_line_a, light_line_a = create_animated_light_lines(
            INCIDENT_ANGLE, MATERIAL_TYPE_A, MATERIAL_TYPE_B, height, interface_y
        )
        self.play(Create(light_line_a), rate_func=linear)

        # -- Animate light line A
        self.wait(2)  # Edit later to fit speaking rate
        self.play(angle_i_line_a.animate.set_value(-50), run_time=4)
        self.play(angle_i_line_a.animate.set_value(80), run_time=4)

        # -- Uncreate light line A
        self.wait(0.75)  # Edit later to fit speaking rate
        light_line_a.clear_updaters()
        self.play(
            LaggedStart(*[Uncreate(line, rate_func=linear) for line in reversed(light_line_a)], lag_ratio=1),
            rate_func=linear,
            run_time=1,
        )

        # -- Uncreate text
        self.wait(0.25)  # Edit later to fit speaking rate
        self.play(Unwrite(material_text_a), Unwrite(material_text_b), run_time=2.5)

        # -- Wait a bit afterwards
        self.wait(1)
