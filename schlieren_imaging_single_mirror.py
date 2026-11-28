from manim import *
from manim_interactive import *

from schlieren_imaging_common import (
    Camera,
    make_mirror,
    make_blocker,
    set_group_z_index,
    make_light_rays_from_point,
    LIGHT_COLOR_A,
    LIGHT_COLOR_B,
    CAMERA_COLOR,
    BLOCKER_COLOR,
)


# Scene
class SchlierenSetup(Scene):
    def construct(self):
        # -- Add mirror
        mirror, center_of_curvature = make_mirror(
            3,
            5.5,
            [6.5, 0, 0],
            -1,
        )
        set_group_z_index(mirror, 2)
        self.add(mirror)
        center_of_curvature_point = center_of_curvature.get_center()

        # -- Add outgoing light rays
        focus_offset = 0.1
        light_focus_point = center_of_curvature_point + focus_offset * UP
        arc_start = 0.05
        arc_end = 1 - arc_start
        num_rays = 4
        self.add(Dot(light_focus_point, color=LIGHT_COLOR_A))
        self.add(
            make_light_rays_from_point(
                light_focus_point,
                mirror,
                arc_start,
                arc_end,
                num_rays,
                LIGHT_COLOR_A,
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
                light_ray_color=LIGHT_COLOR_B,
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
