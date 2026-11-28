from manim import *
from manim_interactive import *

from schlieren_imaging_common import (
    Camera,
    make_grid,
    make_mirror,
    make_blocker,
    make_air_pocket,
    make_air_refracted_rays,
    make_light_rays_from_point,
    make_ray_creating_animation,
    make_ray_uncreating_animation,
    LIGHT_COLOR_A,
    LIGHT_COLOR_B,
    LENS_COLOR,
    CAMERA_COLOR,
    BLOCKER_COLOR,
)


# Helpers
def set_group_z_index(group: VGroup, z_index: int):
    group.z_index = z_index
    for submob in group.family_members_with_points():
        submob.z_index = z_index
    return group


# Scene
class SchlierenSetup(Scene):
    def construct(self):
        # Height and width definitions
        width = config.frame_width
        height = config.frame_height

        max_x = width / 2
        max_y = height / 2

        # print(max_x, max_y)

        self.embed()

        # -- Draw grid
        grid, labels = make_grid(max_x, max_y, 0.5, font_size=16, flip_y_labels=True, do_grid=True)
        self.add(grid)
        self.add(labels)

        # -- Add mirror
        mirror, center_of_curvature = make_mirror(
            3,
            5.5,
            [6.5, 0, 0],
            -1,
        )
        self.add(mirror)
        center_of_curvature_point = center_of_curvature.get_center()

        # -- Add light source
        focus_offset = 0.255
        light_focus_point = center_of_curvature_point + focus_offset * UP
        arc_start = 0.05
        arc_end = 1 - arc_start
        num_rays = 4
        self.add(Dot(light_focus_point, color=LIGHT_COLOR_A))

        # -- Setup camera focusing light rays
        camera_focus_point = center_of_curvature_point + focus_offset * DOWN
        dist_from_focal_point = 0.65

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
        camera_vgroup = camera.create_camera(CAMERA_COLOR, CAMERA_COLOR)
        set_group_z_index(camera_vgroup, 2)
        self.add(camera_vgroup)

        # -- Draw light source rays
        self.play(
            make_ray_creating_animation(
                make_light_rays_from_point(
                    light_focus_point,
                    mirror,
                    arc_start,
                    arc_end,
                    num_rays,
                    LIGHT_COLOR_A,
                )
            )
        )

        # -- Draw reflected light rays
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
        self.play(make_ray_creating_animation(reflected_light_rays))

        # -- Add air pocket
        air_pocket = make_air_pocket([5, 0, 0], 0.5, 2, 130, 60, LENS_COLOR, 0.5)
        self.play(Create(air_pocket))

        # -- Uncreate non-refracted light_rays
        self.play(make_ray_uncreating_animation(reflected_light_rays))

        """
        # -- Draw reflected light rays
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
        # set_group_z_index(camera_vgroup, 2)
        # set_group_z_index(reflected_light_rays, 1)

        # self.play(Create(reflected_light_rays))

        # -- Add air pocket
        air_pocket = make_air_pocket([5, 0, 0], 0.5, 2, 130, 60, LENS_COLOR, 0.5)
        self.play(Create(air_pocket))

        # -- Intersetion test
        hot_air_refracted_reflect_light_rays = make_air_refracted_rays(reflected_light_rays, air_pocket, [-10, 10], blocker=blocker)
        cold_air_refracted_reflect_light_rays = make_air_refracted_rays(reflected_light_rays, air_pocket, [10, -10], blocker=blocker)

        # self.play(*make_ray_creating_animation(hot_air_refracted_reflect_light_rays))
        self.play(*make_ray_creating_animation(cold_air_refracted_reflect_light_rays))
        # self.play(*make_ray_creating_animation(reflected_light_rays))
        """

        # -- Remove grid
        self.remove(grid)
        self.remove(labels)
