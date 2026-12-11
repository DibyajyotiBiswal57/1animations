#Instagram post - https://www.instagram.com/p/DgMcGXHP9Mo/

from manim import *
import numpy as np

# Standard YouTube 16:9 thumbnail resolution (1280x720)
config.pixel_width = 1280
config.pixel_height = 720
config.frame_rate = 30
config.frame_width = 14.22
config.frame_height = 8.0


class YouTubeThumbnail(Scene):
    def construct(self):
        # Violet-black gradient background
        bg = Rectangle(
            width=config.frame_width + 0.5,
            height=config.frame_height + 0.5,
            stroke_width=0,
            fill_opacity=1.0,
        ).set_fill(color=["#1E0B36", "#120624", "#06030C"], opacity=1.0)
        bg.set_sheen_direction(DOWN)
        self.add(bg)

        # Subtle geometric accents behind the title
        outer_ring = Circle(radius=2.9, color="#A855F7", stroke_width=4).set_stroke(opacity=0.35)
        inner_ring = Circle(radius=2.2, color="#38BDF8", stroke_width=3).set_stroke(opacity=0.35)
        wave_accent = FunctionGraph(
            lambda x: 0.45 * np.sin(2.0 * x),
            x_range=[-3.5, 3.5],
            color="#E879F9",
            stroke_width=4,
        ).set_stroke(opacity=0.4)

        # Clean centered title
        title = Text(
            "Welcome to 1 Animations",
            font_size=44,
            color="#F8FAFC",
        ).move_to(ORIGIN)

        self.add(bg, outer_ring, inner_ring, wave_accent, title)
        self.wait(0.1)
