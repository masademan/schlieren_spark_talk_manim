from manim import *
from manim_interactive import *
import numpy as np

# TODO: After making this one, finish the double mirror and 0 mirror setup (0 mirror uses lenses)


# Helpers
def make_camera():
    pass


def make_mirror():
    pass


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
