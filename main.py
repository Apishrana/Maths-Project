
from manim import *
import numpy as np

# Dark mathematical animation
config.background_color = "#080D1A"


class TaylorApproximation(Scene):
    def construct(self):

        BLUE = "#45B7FF"
        YELLOW = "#FFD166"
        GREEN = "#06D6A0"
        RED = "#EF476F"
        WHITE = "#F5F5F5"

        # -------------------------------------------------
        # 1. INTRO
        # -------------------------------------------------

        title = Text(
            "How can a polynomial approximate a curve?",
            font_size=35
        )

        subtitle = Text(
            "The Mathematics of Taylor Series",
            font_size=23,
            color=BLUE
        ).next_to(title, DOWN, buff=0.35)

        self.play(Write(title))
        self.play(FadeIn(subtitle, shift=UP))
        self.wait(1.5)

        self.play(
            FadeOut(title),
            FadeOut(subtitle)
        )

        # -------------------------------------------------
        # 2. SHOW THE SINE CURVE
        # -------------------------------------------------

        axes = Axes(
            x_range=[-5, 5, 1],
            y_range=[-2, 2, 1],
            x_length=11,
            y_length=5,
            axis_config={
                "color": GREY_B,
                "include_numbers": False
            }
        ).shift(DOWN * 0.3)

        x_label = axes.get_x_axis_label("x")
        y_label = axes.get_y_axis_label("y")

        sine = axes.plot(
            lambda x: np.sin(x),
            x_range=[-5, 5],
            color=BLUE,
            stroke_width=4
        )

        sine_label = MathTex(
            r"f(x)=\sin(x)",
            color=BLUE
        ).to_corner(UL)

        self.play(Create(axes))
        self.play(
            FadeIn(x_label),
            FadeIn(y_label)
        )
        self.play(Create(sine), Write(sine_label))
        self.wait(1)

        # -------------------------------------------------
        # 3. MOVING DOT ON CURVE
        # -------------------------------------------------

        dot = Dot(
            axes.c2p(-4, np.sin(-4)),
            color=YELLOW,
            radius=0.09
        )

        tracker = ValueTracker(-4)

        moving_dot = always_redraw(
            lambda: Dot(
                axes.c2p(
                    tracker.get_value(),
                    np.sin(tracker.get_value())
                ),
                color=YELLOW,
                radius=0.09
            )
        )

        tangent = always_redraw(
            lambda: axes.plot(
                lambda x: (
                    np.sin(tracker.get_value())
                    + np.cos(tracker.get_value())
                    * (x - tracker.get_value())
                ),
                x_range=[
                    tracker.get_value() - 1.1,
                    tracker.get_value() + 1.1
                ],
                color=YELLOW,
                stroke_width=3
            )
        )

        self.play(
            FadeIn(moving_dot),
            Create(tangent)
        )

        self.play(
            tracker.animate.set_value(0),
            run_time=4,
            rate_func=smooth
        )

        self.wait(0.5)

        # -------------------------------------------------
        # 4. ZOOM INTO ZERO
        # -------------------------------------------------

        zoom_text = Text(
            "Let's zoom in near x = 0",
            font_size=27,
            color=YELLOW
        ).to_edge(UP)

        self.play(Write(zoom_text))

        self.play(
            tracker.animate.set_value(0),
            run_time=1
        )

        self.play(
            self.camera.frame.animate.scale(0.55)
            if hasattr(self.camera, "frame")
            else FadeOut(zoom_text),
            run_time=1.5
        )

        self.play(FadeOut(zoom_text))

        # -------------------------------------------------
        # 5. FIRST APPROXIMATION: P1(x) = x
        # -------------------------------------------------

        self.play(
            FadeOut(moving_dot),
            FadeOut(tangent)
        )

        p1 = axes.plot(
            lambda x: x,
            x_range=[-5, 5],
            color=YELLOW,
            stroke_width=4
        )

        formula = MathTex(
            r"P_1(x)=x",
            color=YELLOW
        ).to_corner(UR)

        explanation = Text(
            "The tangent line matches the slope at zero.",
            font_size=22
        ).to_edge(DOWN)

        self.play(
            Create(p1),
            Write(formula),
            FadeIn(explanation)
        )

        self.wait(2)
        self.play(FadeOut(explanation))

        # -------------------------------------------------
        # 6. BUILD POLYNOMIAL TERM BY TERM
        # -------------------------------------------------

        terms = [
            (
                lambda x: x - x**3 / 6,
                r"P_3(x)=x-\frac{x^3}{3!}",
                GREEN
            ),
            (
                lambda x: x - x**3 / 6 + x**5 / 120,
                r"P_5(x)=x-\frac{x^3}{3!}+\frac{x^5}{5!}",
                YELLOW
            ),
            (
                lambda x: (
                    x - x**3 / 6
                    + x**5 / 120
                    - x**7 / 5040
                ),
                r"P_7(x)=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\frac{x^7}{7!}",
                GREEN
            )
        ]

        current_graph = p1
        current_formula = formula

        for function, expression, color in terms:

            new_graph = axes.plot(
                function,
                x_range=[-3.5, 3.5],
                color=color,
                stroke_width=4
            )

            new_formula = MathTex(
                expression,
                color=color
            ).scale(0.72).to_corner(UR)

            self.play(
                Transform(current_graph, new_graph),
                Transform(current_formula, new_formula),
                run_time=2
            )

            self.wait(1)

        # -------------------------------------------------
        # 7. COMPARE WITH ORIGINAL SINE
        # -------------------------------------------------

        self.play(
            current_graph.animate.set_color(YELLOW),
            sine.animate.set_color(BLUE)
        )

        legend = VGroup(
            Dot(color=BLUE),
            Text("sin(x)", font_size=21),
            Dot(color=YELLOW),
            Text("Taylor polynomial", font_size=21)
        ).arrange(RIGHT, buff=0.2).to_edge(DOWN)

        self.play(FadeIn(legend))
        self.wait(2)

        # -------------------------------------------------
        # 8. TAYLOR FORMULA
        # -------------------------------------------------

        self.play(
            FadeOut(axes),
            FadeOut(sine),
            FadeOut(current_graph),
            FadeOut(current_formula),
            FadeOut(legend),
            FadeOut(x_label),
            FadeOut(y_label),
            FadeOut(sine_label)
        )

        heading = Text(
            "Where do these coefficients come from?",
            font_size=32
        ).to_edge(UP)

        self.play(Write(heading))

        equations = VGroup(
            MathTex(r"f(a)", color=BLUE),
            MathTex(r"f'(a)(x-a)", color=GREEN),
            MathTex(r"\frac{f''(a)}{2!}(x-a)^2", color=YELLOW),
            MathTex(r"\frac{f'''(a)}{3!}(x-a)^3", color=RED),
            MathTex(r"\cdots")
        ).arrange(DOWN, buff=0.35)

        self.play(
            LaggedStart(
                *[Write(eq) for eq in equations],
                lag_ratio=0.5
            ),
            run_time=4
        )

        self.wait(1)

        final_formula = MathTex(
            r"f(x)=\sum_{n=0}^{\infty}"
            r"\frac{f^{(n)}(a)}{n!}(x-a)^n"
        ).scale(1.1)

        self.play(
            FadeOut(equations),
            Transform(heading, Text(
                "The Taylor Series",
                font_size=34
            ).to_edge(UP)),
            Write(final_formula)
        )

        self.wait(2)

        # -------------------------------------------------
        # 9. WHAT EACH DERIVATIVE DOES
        # -------------------------------------------------

        self.play(
            FadeOut(final_formula),
            FadeOut(heading)
        )

        concepts = VGroup(
            Text("f(a)  →  Position", color=BLUE, font_size=30),
            Text("f'(a)  →  Slope", color=GREEN, font_size=30),
            Text("f''(a)  →  Curvature", color=YELLOW, font_size=30),
            Text("Higher derivatives → More detail", color=RED, font_size=27)
        ).arrange(DOWN, buff=0.55)

        for concept in concepts:
            self.play(
                FadeIn(concept, shift=RIGHT),
                run_time=0.8
            )
            self.wait(0.5)

        self.wait(1)

        # -------------------------------------------------
        # 10. FINAL MESSAGE
        # -------------------------------------------------

        self.play(FadeOut(concepts))

        final = Text(
            "A complicated curve...",
            font_size=34
        )

        final2 = Text(
            "...built from simple polynomial terms.",
            font_size=30,
            color=YELLOW
        ).next_to(final, DOWN, buff=0.5)

        self.play(Write(final))
        self.play(Write(final2))
        self.wait(2)

        thanks = Text(
            "Thank You",
            font_size=45,
            color=BLUE
        )

        self.play(
            FadeOut(final),
            FadeOut(final2),
            FadeIn(thanks, scale=1.5)
        )

        self.wait(3)
