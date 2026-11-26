from manim import *
from manim_interactive import *

from schlieren_imaging_common import (
    Camera,
    make_grid,
    make_mirror,
    make_blocker,
    make_light_rays_from_point,
    make_light_rays_between_mirrors,
    LIGHT_COLOR_A,
    LIGHT_COLOR_B,
    CAMERA_COLOR,
    BLOCKER_COLOR,
)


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

        # -- Add grid
        # grid, labels = make_grid(max_x, max_y, 0.5, font_size=16, flip_y_labels=True, do_grid=True)
        # self.add(grid)
        # self.add(labels)

        # -- Add mirrors
        mirror_center_a = np.array([6.5, 0, 0])
        mirror_center_b = np.array([-6.5, 0, 0])
        mirror_radius = 1.5
        mirror_focal_len = 3.5

        mirror_a, center_of_curvature_a = make_mirror(
            mirror_radius,
            mirror_focal_len,
            mirror_center_a,
            -1,
        )
        self.add(mirror_a)
        # self.add(center_of_curvature_a)

        mirror_b, center_of_curvature_b = make_mirror(
            mirror_radius,
            mirror_focal_len,
            mirror_center_b,
            1,
        )
        self.add(mirror_b)
        # self.add(center_of_curvature_b)
        # center_of_curvature_point = center_of_curvature.get_center()

        # -- Add parallel light rays
        arc_start = 0.05
        arc_end = 1 - arc_start
        num_rays = 4
        parallel_light_rays = make_light_rays_between_mirrors(
            mirror_a, mirror_b, arc_start, arc_end, arc_end, arc_start, num_rays, LIGHT_COLOR_B
        )
        self.add(parallel_light_rays)

        # -- Add light source and rays
        light_source_point = np.array([-2.5, -2.5, 0])

        self.add(Dot(light_source_point, color=LIGHT_COLOR_A))
        self.add(
            make_light_rays_from_point(
                light_source_point,
                mirror_b,
                arc_start,
                arc_end,
                num_rays,
                light_ray_color=LIGHT_COLOR_A,
            )
        )

        # -- Add light focusing at camera
        light_focus_point = mirror_center_a + mirror_center_b - light_source_point
        light_vector = light_focus_point - mirror_center_a
        light_vector_unit = light_vector / np.linalg.norm(light_vector)
        light_vector_angle = np.atan2(light_vector_unit[1], light_vector_unit[0])

        dist_from_focal_point = 0.7

        self.add(make_light_rays_from_point(
            light_focus_point,
            mirror_a,
            arc_start,
            arc_end,
            num_rays,
            light_ray_color=LIGHT_COLOR_A,
            extension_amount=dist_from_focal_point,
            extension_direction=light_vector
        ))

        # -- Add blocker
        blocker = make_blocker(
            0.2,
            0.4,
            -45,
            BLOCKER_COLOR,
        )
        blocker.align_to(light_focus_point, UL)
        blocker.shift(0.05 * DOWN)
        blocker.rotate(light_vector_angle - PI, about_point=light_focus_point)
        self.add(blocker)

        # -- Add camera
        camera = Camera(0.5, 1, 0.5, 0.25, angle_deg=(light_vector_angle - PI) / DEGREES)
        camera.align_with_point_to_lens(light_focus_point + dist_from_focal_point * light_vector_unit)
        self.add(camera.create_camera(CAMERA_COLOR, CAMERA_COLOR))

        # -- Remove grid and labels
        # self.remove(grid)
        # self.remove(labels)
