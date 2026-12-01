from manim import *
from manim_interactive import *

from schlieren_imaging_common import (
    Camera,
    make_grid,
    make_mirror,
    make_blocker,
    make_air_pocket,
    set_group_z_index,
    make_air_refracted_rays,
    reverse_line_directions,
    make_light_rays_from_point,
    make_ray_creating_animation,
    make_ray_uncreating_animation,
    LIGHT_COLOR_A,
    LIGHT_COLOR_B,
    LENS_COLOR,
    CAMERA_COLOR,
    BLOCKER_COLOR,
)


def make_colored_area_in_air_pocket(
    air_pocket: ArcPolygon,
    radius: int | float,
    colors: list[ManimColor] = [WHITE, DARK_GRAY],
    opacitities: list[float] = [0.5, 0.7],
    buffer: int | float = 0,
) -> VGroup[Circle]:
    top_circle = Circle(radius, colors[0], fill_opacity=opacitities[0])
    top_circle.shift(air_pocket.get_top() - top_circle.get_top() + buffer * DOWN)

    bottom_circle = Circle(radius, colors[1], fill_opacity=opacitities[1])
    bottom_circle.shift(air_pocket.get_bottom() - bottom_circle.get_bottom() + buffer * UP)

    return VGroup(top_circle, bottom_circle)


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

        # -- Setup scene
        # # -- Draw grid
        # grid, labels = make_grid(max_x, max_y, 0.5, font_size=16, flip_y_labels=True, do_grid=True)
        # self.add(grid)
        # self.add(labels)

        # # -- Add mirror
        mirror, center_of_curvature = make_mirror(
            3,
            5.5,
            [6.5, 0, 0],
            -1,
        )
        set_group_z_index(mirror, 2)
        self.add(mirror)
        center_of_curvature_point = center_of_curvature.get_center()

        # # -- Add light source
        focus_offset = 0.255
        light_focus_point = center_of_curvature_point + focus_offset * UP
        arc_start = 0.05
        arc_end = 1 - arc_start
        num_rays = 4
        self.add(Dot(light_focus_point, color=LIGHT_COLOR_A))

        # -- Setup camera focusing light rays
        camera_focus_point = center_of_curvature_point + focus_offset * DOWN
        dist_from_focal_point = 0.65

        # # -- Add blocker
        blocker = make_blocker(
            0.2,
            0.4,
            -45,
            BLOCKER_COLOR,
        )
        blocker.align_to(camera_focus_point, UL)
        blocker.shift(0.05 * DOWN)
        set_group_z_index(blocker, 2)
        self.add(blocker)

        # # -- Add camera
        camera = Camera(0.5, 1, 0.5, 0.25, angle_deg=0)
        camera.align_with_point_to_lens(camera_focus_point + dist_from_focal_point * LEFT)
        camera_vgroup = camera.create_camera(CAMERA_COLOR, CAMERA_COLOR)
        set_group_z_index(camera_vgroup, 2)
        self.add(camera_vgroup)

        # -- Draw light source rays
        # self.wait(2)  # Edit later to fit speaking rate
        source_light_rays = make_light_rays_from_point(
            light_focus_point,
            mirror,
            arc_start,
            arc_end,
            num_rays,
            LIGHT_COLOR_A,
        )

        animated_source_light_rays = source_light_rays.copy()
        self.play(make_ray_creating_animation(animated_source_light_rays))

        # -- Draw reflected light rays
        # self.wait(2)  # Edit later to fit speaking rate
        reflected_light_rays = make_light_rays_from_point(
            camera_focus_point,
            mirror,
            arc_start,
            arc_end,
            num_rays,
            light_ray_color=LIGHT_COLOR_B,
            reverse_line_ends=True,
            reverse_line_order=True,
            extension_amount=dist_from_focal_point,
            extension_direction=LEFT,
        )

        animated_reflected_light_rays = reflected_light_rays.copy()
        self.play(make_ray_creating_animation(animated_reflected_light_rays))

        # -- Uncreate non-refracted light rays
        # self.wait(2)  # Edit later to fit speaking rate
        reverse_line_directions(animated_source_light_rays)
        reverse_line_directions(animated_reflected_light_rays)
        self.play(make_ray_uncreating_animation(animated_source_light_rays))
        self.play(make_ray_uncreating_animation(animated_reflected_light_rays))

        # -- Add air pocket
        # self.wait(2)  # Edit later to fit speaking rate
        air_pocket = make_air_pocket([5, 0, 0], 0.5, 2, 80, 80, LENS_COLOR, 0.5)
        animated_air_pocket = air_pocket.copy()
        self.play(FadeIn(animated_air_pocket))

        # -- Draw obvious hot air refracted light rays
        # self.wait(2)  # Edit later to fit speaking rate
        refraction_reflected_light_rays = VGroup(*reflected_light_rays.copy()[1:3])
        extra_reflected_light_rays = VGroup(reflected_light_rays[0].copy(), reflected_light_rays[3].copy())

        hot_air_angle_change = 10  # 10 deg for obvious, 4 deg for subtle
        hot_air_refracted_reflect_light_rays = make_air_refracted_rays(
            refraction_reflected_light_rays.copy(),
            air_pocket.copy(),
            [-hot_air_angle_change, hot_air_angle_change],
            blocker=blocker,
        )
        self.play(
            make_ray_creating_animation(hot_air_refracted_reflect_light_rays),
            make_ray_creating_animation(extra_reflected_light_rays),
        )

        # -- Uncreate unnecessary light rays
        # self.wait(2)  # Edit later to fit speaking rate
        reverse_line_directions(extra_reflected_light_rays)
        self.play(make_ray_uncreating_animation(extra_reflected_light_rays))

        # -- Draw colors we see the hot air pocket as
        # self.wait(2)  # Edit later to fit speaking rate
        colored_area_hot_air = make_colored_area_in_air_pocket(air_pocket, 0.25, opacitities=[0.5, 0.7], buffer=0.05)
        self.play(FadeIn(colored_area_hot_air))

        # -- Uncreate the obvious hot air refracted light rays and air pocket colors
        # self.wait(2)  # Edit later to fit speaking rate
        reverse_line_directions(hot_air_refracted_reflect_light_rays)
        self.play(
            LaggedStart(
                make_ray_uncreating_animation(hot_air_refracted_reflect_light_rays),
                FadeOut(colored_area_hot_air),
                lag_ratio=0.6,
            )
        )

        # -- Draw obvious cold air refracted light rays
        # self.wait(2)  # Edit later to fit speaking rate
        cold_air_angle_change = hot_air_angle_change
        cold_air_refracted_reflect_light_rays = make_air_refracted_rays(
            refraction_reflected_light_rays.copy(),
            air_pocket.copy(),
            [cold_air_angle_change, -cold_air_angle_change],
            blocker=blocker,
        )
        self.play(make_ray_creating_animation(cold_air_refracted_reflect_light_rays))

        # -- Draw colors we see the cold air pocket as
        # self.wait(2)  # Edit later to fit speaking rate
        colored_area_cold_air = make_colored_area_in_air_pocket(
            air_pocket, 0.25, opacitities=[0.7, 0.5], colors=[DARK_GRAY, WHITE], buffer=0.1
        )
        self.play(FadeIn(colored_area_cold_air))

        # -- Uncreate the obvious cold air refracted light rays and air pocket colors
        # self.wait(2)  # Edit later to fit speaking rate
        reverse_line_directions(cold_air_refracted_reflect_light_rays)
        self.play(
            LaggedStart(
                make_ray_uncreating_animation(cold_air_refracted_reflect_light_rays),
                FadeOut(colored_area_cold_air),
                lag_ratio=0.6,
            )
        )

        # -- Remove grid
        # self.remove(grid)
        # self.remove(labels)
