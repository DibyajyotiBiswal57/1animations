#Instagram Reel - https://www.instagram.com/reel/DgMe7DphLK1/?cnvx=YTJxZzlzaHk5ZGU2
from manim import *
import numpy as np

# Instagram Reel 9:16 vertical configuration (1080x1920 @ 60fps)
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_rate = 60
config.frame_width = 8.0
config.frame_height = 14.22


class InstagramReel60s(Scene):
    def construct(self):
        # Persistent violet-black gradient background
        bg_gradient = Rectangle(
            width=config.frame_width + 0.5,
            height=config.frame_height + 0.5,
            stroke_width=0,
            fill_opacity=1.0,
        ).set_fill(color=["#1E0B36", "#120624", "#06030C"], opacity=1.0)
        bg_gradient.set_sheen_direction(DOWN)
        self.add(bg_gradient)

        # --- ACT 1: Geometry, Polygons & Polar Rose (15.0s total) ---
        ring_outer = Circle(radius=2.2, color="#A855F7", stroke_width=5)
        ring_inner = Circle(radius=1.5, color="#38BDF8", stroke_width=4)
        square_a = Square(side_length=2.1, color="#E879F9", stroke_width=4)
        square_b = Square(side_length=2.1, color="#2DD4BF", stroke_width=4).rotate(PI / 4)

        self.play(Create(ring_outer), Create(ring_inner), run_time=1.4, rate_func=smooth)
        self.play(Create(square_a), Create(square_b), run_time=1.4, rate_func=smooth)
        self.play(
            Rotate(square_a, angle=PI / 2),
            Rotate(square_b, angle=-PI / 2),
            ring_outer.animate.scale(1.08),
            ring_inner.animate.scale(0.92),
            run_time=2.2,
            rate_func=smooth,
        )

        poly3 = RegularPolygon(n=3, radius=1.8, color="#C084FC", stroke_width=6)
        poly6 = RegularPolygon(n=6, radius=1.8, color="#F472B6", stroke_width=6)
        rose = ParametricFunction(
            lambda t: np.array([
                1.9 * np.cos(4 * t) * np.cos(t),
                1.9 * np.cos(4 * t) * np.sin(t),
                0.0,
            ]),
            t_range=[0, 2 * np.pi],
            color="#38BDF8",
            stroke_width=5,
        )

        self.play(
            ReplacementTransform(VGroup(ring_outer, ring_inner, square_a, square_b), poly3),
            run_time=1.3,
            rate_func=smooth,
        )
        self.play(Transform(poly3, poly6), run_time=1.2, rate_func=smooth)
        self.play(Transform(poly3, rose), run_time=1.8, rate_func=smooth)
        self.play(Rotate(poly3, angle=2 * PI), run_time=3.5, rate_func=linear)
        self.play(FadeOut(poly3), run_time=2.2, rate_func=smooth)
        # Act 1 total: 15.0s

        # --- ACT 2: Sine/Cosine Waves + Lissajous Curve (17.0s total) ---
        axes = Axes(
            x_range=[0, 4 * np.pi, np.pi],
            y_range=[-1.5, 1.5, 0.5],
            x_length=6.4,
            y_length=3.6,
            axis_config={"color": "#6B5B95", "stroke_width": 2.5},
        )

        sine_wave = axes.plot(lambda x: np.sin(x), color="#38BDF8", stroke_width=6)
        cos_wave = axes.plot(lambda x: np.cos(x), color="#FACC15", stroke_width=5).set_stroke(
            opacity=0.85
        )

        self.play(Create(axes), run_time=1.5, rate_func=smooth)
        self.play(Create(sine_wave), Create(cos_wave), run_time=2.0, rate_func=smooth)

        tracer = Dot(color="#F472B6", radius=0.13)
        tracer.move_to(sine_wave.get_start())
        self.add(tracer)
        self.play(MoveAlongPath(tracer, sine_wave), run_time=3.0, rate_func=linear)

        mod_wave = axes.plot(
            lambda x: np.sin(2.5 * x) * np.exp(-0.08 * x),
            color="#C084FC",
            stroke_width=6,
        )
        self.play(
            FadeOut(tracer),
            FadeOut(cos_wave),
            ReplacementTransform(sine_wave, mod_wave),
            run_time=2.0,
            rate_func=smooth,
        )

        lissajous = ParametricFunction(
            lambda t: np.array([
                2.5 * np.sin(3 * t),
                2.5 * np.sin(2 * t + PI / 4),
                0.0,
            ]),
            t_range=[0, 2 * np.pi],
            color="#2DD4BF",
            stroke_width=6,
        )
        liss_dot = Dot(color="#FACC15", radius=0.13)
        liss_dot.move_to(lissajous.get_start())

        self.play(
            FadeOut(axes),
            ReplacementTransform(mod_wave, lissajous),
            FadeIn(liss_dot),
            run_time=2.0,
            rate_func=smooth,
        )
        self.play(MoveAlongPath(liss_dot, lissajous), run_time=4.5, rate_func=linear)
        self.play(FadeOut(lissajous), FadeOut(liss_dot), run_time=2.0, rate_func=smooth)
        # Act 2 total: 17.0s

        # --- ACT 3: Vector Field & Linear Transformations (16.0s total) ---
        grid = NumberPlane(
            x_range=[-4, 4, 1],
            y_range=[-7, 7, 1],
            x_length=8.0,
            y_length=14.22,
            background_line_style={
                "stroke_color": "#3B1D5E",
                "stroke_width": 1.5,
                "stroke_opacity": 0.7,
            },
            axis_config={
                "stroke_color": "#8B5CF6",
                "stroke_width": 2.2,
            },
        )

        vec_field = ArrowVectorField(
            lambda pos: np.array([-pos[1] * 0.45, pos[0] * 0.45, 0.0]),
            x_range=[-3.2, 3.2, 1.6],
            y_range=[-5.6, 5.6, 1.4],
            length_func=lambda norm: 0.42 * np.tanh(norm),
            color="#E879F9",
        )

        orbit_circle = Circle(radius=1.8, color="#38BDF8", stroke_width=5)
        orbit_dot = Dot(color="#FACC15", radius=0.14).move_to(orbit_circle.point_at_angle(0))

        self.play(Create(grid), run_time=1.5, rate_func=smooth)
        self.play(Create(vec_field), Create(orbit_circle), FadeIn(orbit_dot), run_time=2.5, rate_func=smooth)

        self.play(
            grid.animate.apply_matrix([[1.0, 0.25], [0.0, 1.0]]),
            vec_field.animate.apply_matrix([[1.0, 0.25], [0.0, 1.0]]),
            MoveAlongPath(orbit_dot, orbit_circle),
            run_time=4.5,
            rate_func=smooth,
        )
        self.play(
            grid.animate.apply_matrix([[1.0, -0.25], [0.0, 1.0]]),
            vec_field.animate.apply_matrix([[1.0, -0.25], [0.0, 1.0]]),
            Rotate(orbit_circle, angle=PI),
            run_time=4.0,
            rate_func=smooth,
        )
        self.play(
            FadeOut(orbit_dot),
            FadeOut(orbit_circle),
            FadeOut(vec_field),
            FadeOut(grid),
            run_time=3.5,
            rate_func=smooth,
        )
        # Act 3 total: 16.0s

        # --- ACT 4: Ending Title Card (12.0s total) ---
        final_title = Text(
            "Welcome to 1 Animations",
            font_size=34,
            color="#F8FAFC",
        ).move_to(ORIGIN)

        self.play(Write(final_title), run_time=2.0, rate_func=smooth)
        self.wait(10.0)
        # Act 4 total: 12.0s -> Grand total: 60.0s
