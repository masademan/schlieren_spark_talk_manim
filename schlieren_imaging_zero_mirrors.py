from manim import *
from manim_interactive import *

from schlieren_imaging_common import (
    Camera,
    make_grid,
    make_lens,
    make_blocker,
    make_light_rays_from_point,
    make_light_rays_between_curves,
    LIGHT_COLOR_A,
    CAMERA_COLOR,
    BLOCKER_COLOR,
)

# lens use the from_point for the light going in/out of the lens, and the between mirrors for when going through the lens


# Scene
class SchlierenSetup(Scene):
    def construct(self):
        # Height and width definitions
        width = config.frame_width
        height = config.frame_height

        max_x = width / 2
        max_y = height / 2

        # self.embed()

        # -- Add grid
        # grid, labels = make_grid(max_x, max_y, 0.5, font_size=16, flip_y_labels=True, do_grid=True)
        # self.add(grid)
        # self.add(labels)

        # # -- Add lenses
        lens_opacity = 0.7
        lens_radius = 2
        lens_focal_len = 4.5
        
        lens_a_data = make_lens(
            lens_radius,
            lens_focal_len,
            [3.5, 0, 0],
            lens_opacity=lens_opacity,
        )
        self.add(lens_a_data["lens"])

        lens_b_data = make_lens(
            lens_radius,
            lens_focal_len,
            [-2, 0, 0],
            lens_opacity=lens_opacity,
        )
        self.add(lens_b_data["lens"])

        # # -- Add light source
        light_source_point = np.array([6.5, 0, 0])
        arc_start = 0.1
        arc_end = 1 - arc_start
        num_rays = 4

        self.add(
            make_light_rays_from_point(
                light_source_point,
                lens_a_data["midline"],
                arc_start,
                arc_end,
                num_rays,
                LIGHT_COLOR_A,
            )
        )
        self.add(Dot(light_source_point, color=LIGHT_COLOR_A))

        # # -- Add parallel light rays
        self.add(
            make_light_rays_between_curves(
                lens_a_data["midline"],
                lens_b_data["midline"],
                arc_start,
                arc_end,
                arc_start,
                arc_end,
                num_rays,
                LIGHT_COLOR_A,
            )
        )

        # # -- Add focusing light rays
        light_focus_point = lens_b_data["midpoint"] + lens_a_data["midpoint"] - light_source_point
        dist_from_focal_point = 0.35

        self.add(make_light_rays_from_point(
            light_focus_point,
            lens_b_data["midline"],
            arc_start,
            arc_end,
            num_rays,
            LIGHT_COLOR_A,
            extension_amount=dist_from_focal_point
        ))

        # # -- Add blocker
        blocker = make_blocker(
            0.2,
            0.4,
            -45,
            BLOCKER_COLOR,
        )
        blocker.align_to(light_focus_point, UL)
        blocker.shift(0.05 * DOWN)
        self.add(blocker)

        # # -- Add camera
        camera = Camera(0.5, 1, 0.5, 0.25, angle_deg=0)
        camera.align_with_point_to_lens(light_focus_point + dist_from_focal_point * LEFT)
        self.add(camera.create_camera(CAMERA_COLOR, CAMERA_COLOR))

        # -- Remove grid and labels
        # self.remove(grid)
        # self.remove(labels)
