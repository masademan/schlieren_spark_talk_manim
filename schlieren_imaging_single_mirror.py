from manim import *
from manim_interactive import *
import numpy as np
from manim.typing import Vector3D
from annotated_types import Literal

# TODO: After making this one, finish the double mirror and 0 mirror setup (0 mirror uses lenses)


# Helpers
def make_camera():
    pass


def make_mirror(
    mirror_radius: int | float,
    mirror_focal_len: int | float,
    mirror_center: Vector3D = ORIGIN,
    facing_dir: Literal[-1, 1] = 1,
):
    """
    if facing_dir is 1, the mirror will be facing the right side, otherwise, it'll be facing the left side
    """
    if mirror_radius > 2 * mirror_focal_len:
        raise ValueError(f"mirror_radius {mirror_radius} is too big for mirror_focal_len {mirror_focal_len}")

    angle = np.arcsin(mirror_radius / mirror_focal_len * 2)

    return Arc(
        radius=mirror_focal_len * 2,
        start_angle=-angle if facing_dir == -1 else 180 - angle,
        angle=angle if facing_dir == -1 else 180 + angle,
        arc_center=mirror_center + facing_dir * mirror_focal_len * 2 * RIGHT,
    )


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

        self.embed()

        # -- Draw mirror
        self.play(Create(make_mirror(1.5, 2)))