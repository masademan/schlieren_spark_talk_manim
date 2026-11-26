from manim import *
from manim_interactive import *

from schlieren_imaging_common import (
    Camera,
    make_grid,
    make_lens,
    make_blocker,
    make_light_rays_from_point,
    make_light_rays_between_mirrors,
    LIGHT_COLOR_A,
    LIGHT_COLOR_B,
    LENS_COLOR,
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

        # print(max_x, max_y)

        # self.embed()

        """
        # -- Draw grid
        self.play(*[Create(item) for item in make_grid(max_x, max_y, 0.5, font_size=16, flip_y_labels=True, do_grid=True)])

        # -- Draw lens
        # self.play(*[Create(item) for item in make_lens(3, 4, ORIGIN, LENS_COLOR)])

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
        grid, labels = make_grid(max_x, max_y, 0.5, font_size=16, flip_y_labels=True, do_grid=True)
        self.add(grid)
        self.add(labels)

        # # -- Add mirror
        # mirror, center_of_curvature = make_mirror(
        #     3,
        #     5.5,
        #     [6.5, 0, 0],
        #     -1,
        # )
        # self.add(mirror)
        # # self.add(center_of_curvature)
        # center_of_curvature_point = center_of_curvature.get_center()

        # # -- Add outgoing light rays
        # focus_offset = 0.1
        # light_focus_point = center_of_curvature_point + focus_offset * UP
        # arc_start = 0.05
        # arc_end = 1 - arc_start
        # num_rays = 4
        # self.add(Dot(light_focus_point, color=LIGHT_COLOR_A))
        # self.add(
        #     make_light_rays_from_point(
        #         light_focus_point,
        #         mirror,
        #         arc_start,
        #         arc_end,
        #         num_rays,
        #         LIGHT_COLOR_A,
        #     )
        # )

        # # -- Add camera focusing light rays
        # camera_focus_point = center_of_curvature_point + focus_offset * DOWN
        # dist_from_focal_point = 0.7
        # self.add(
        #     make_light_rays_from_point(
        #         camera_focus_point,
        #         mirror,
        #         arc_start,
        #         arc_end,
        #         num_rays,
        #         light_ray_color=LIGHT_COLOR_B,
        #         extension_amount=dist_from_focal_point,
        #         extension_direction=LEFT,
        #     )
        # )

        # # -- Add blocker
        # blocker = make_blocker(
        #     0.2,
        #     0.4,
        #     -45,
        #     BLOCKER_COLOR,
        # )
        # blocker.align_to(camera_focus_point, UL)
        # blocker.shift(0.05 * DOWN)
        # self.add(blocker)

        # # -- Add camera
        # camera = Camera(0.5, 1, 0.5, 0.25, angle_deg=0)
        # camera.align_with_point_to_lens(camera_focus_point + dist_from_focal_point * LEFT)
        # self.add(camera.create_camera(CAMERA_COLOR, CAMERA_COLOR))

        # -- Remove grid and labels
        # self.remove(grid)
        # self.remove(labels)
