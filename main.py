from manim import *
import numpy as np


class TaylorApproximation(Scene):
    def construct(self):

        self.camera.background_color = "#10131C"

        # Title
        title = Text("Approximating sin(x)", font_size=38).to_edge(UP)

        self.play(Write(title))

        # Coordinate system
        axes = Axes(
            x_range=[-5, 5, 1],
            y_range=[-2, 2, 1],
            x_length=11,
            y_length=5,
            axis_config={"color": GREY_B, "include_numbers": True},
        )

        self.play(Create(axes))

        # Actual sine function
        sine = axes.plot(lambda x: np.sin(x), color=BLUE, stroke_width=4)

        sine_label = Text("Actual sin(x)", font_size=22, color=BLUE).to_corner(UR)

        self.play(Create(sine), FadeIn(sine_label))

        # Taylor approximations
        functions = [
            lambda x: x,
            lambda x: x - x**3 / 6,
            lambda x: x - x**3 / 6 + x**5 / 120,
            lambda x: x - x**3 / 6 + x**5 / 120 - x**7 / 5040,
        ]

        formulas = [
            r"P_1(x)=x",
            r"P_3(x)=x-\frac{x^3}{3!}",
            r"P_5(x)=x-\frac{x^3}{3!}+\frac{x^5}{5!}",
            r"P_7(x)=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\frac{x^7}{7!}",
        ]

        colors = [YELLOW, GREEN, ORANGE, PINK]

        current_formula = None

        for i, (func, formula, color) in enumerate(zip(functions, formulas, colors)):

            graph = axes.plot(func, x_range=[-3.5, 3.5], color=color, stroke_width=3)

            equation = MathTex(formula, color=color, font_size=32).to_corner(DL)

            self.play(Create(graph), FadeIn(equation), run_time=1.5)

            self.wait(1)

            if current_formula:
                self.remove(current_formula)

            current_formula = equation

        self.wait(3)
