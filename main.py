
from manim import *
import numpy as np

config.background_color = "#080D1A"


class TaylorApproximation(Scene):

    def construct(self):

        # ==========================================
        # COLORS
        # ==========================================

        BLUE = "#45B7FF"
        GREEN = "#06D6A0"
        YELLOW = "#FFD166"
        RED = "#EF476F"
        WHITE = "#FFFFFF"

        # ==========================================
        # PART 1: INTRODUCTION
        # ==========================================

        title = Text(
            "Taylor Approximation",
            font_size=48,
            color=BLUE
        )

        subtitle = Text(
            "Understanding complicated functions",
            font_size=25
        ).next_to(title, DOWN, buff=0.4)

        self.play(Write(title))
        self.play(FadeIn(subtitle, shift=UP))
        self.wait(2)

        self.play(
            FadeOut(title),
            FadeOut(subtitle)
        )

        # ==========================================
        # PART 2: THE PROBLEM
        # ==========================================

        heading = Text(
            "What if we could approximate any curve?",
            font_size=34
        ).to_edge(UP)

        self.play(Write(heading))

        problem = VGroup(
            Text(
                "Some mathematical functions are complicated.",
                font_size=26
            ),
            Text(
                "Polynomials are much easier to calculate.",
                font_size=26
            ),
            Text(
                "Can polynomials imitate complicated functions?",
                font_size=26,
                color=YELLOW
            )
        ).arrange(DOWN, buff=0.55)

        for line in problem:
            self.play(FadeIn(line, shift=UP))
            self.wait(1)

        self.wait(1)

        self.play(
            FadeOut(problem),
            FadeOut(heading)
        )

        # ==========================================
        # PART 3: WHAT IS A POLYNOMIAL?
        # ==========================================

        heading = Text(
            "A polynomial is built from simple powers",
            font_size=34
        ).to_edge(UP)

        self.play(Write(heading))

        # Equation with separately colored terms

        polynomial = MathTex(
            r"P(x)=",
            r"a_0",
            r"+",
            r"a_1x",
            r"+",
            r"a_2x^2",
            r"+",
            r"a_3x^3",
            r"+\cdots",
            font_size=48
        )

        # Color individual terms

        polynomial[1].set_color(BLUE)
        polynomial[3].set_color(GREEN)
        polynomial[5].set_color(YELLOW)
        polynomial[7].set_color(RED)

        self.play(
            Write(polynomial),
            run_time=2
        )

        self.wait(1)

        # Matching explanations

        explanation = VGroup(
            Text(
                "Constant term",
                color=BLUE,
                font_size=27
            ),
            Text(
                "Linear term",
                color=GREEN,
                font_size=27
            ),
            Text(
                "Quadratic term",
                color=YELLOW,
                font_size=27
            ),
            Text(
                "Higher powers",
                color=RED,
                font_size=27
            )
        ).arrange(DOWN, buff=0.3)

        explanation.next_to(
            polynomial,
            DOWN,
            buff=0.65
        )

        for item in explanation:
            self.play(
                FadeIn(item, shift=UP),
                run_time=0.7
            )
            self.wait(0.5)

        self.wait(2)

        self.play(
            FadeOut(heading),
            FadeOut(polynomial),
            FadeOut(explanation)
        )

        # ==========================================
        # PART 4: WHY DO WE NEED DERIVATIVES?
        # ==========================================

        heading = Text(
            "How do we make an approximation accurate?",
            font_size=32
        ).to_edge(UP)

        self.play(Write(heading))

        derivative_explanations = [
            (
                r"f(a)",
                "Matches the function's height",
                BLUE
            ),
            (
                r"f'(a)",
                "Matches the slope",
                GREEN
            ),
            (
                r"f''(a)",
                "Matches the curvature",
                YELLOW
            ),
            (
                r"f'''(a)",
                "Matches higher-order behaviour",
                RED
            )
        ]

        for formula, description, color in derivative_explanations:

            eq = MathTex(
                formula,
                color=color,
                font_size=43
            )

            desc = Text(
                description,
                font_size=26
            )

            group = VGroup(
                eq,
                desc
            ).arrange(RIGHT, buff=0.7)

            self.play(
                FadeIn(group, shift=RIGHT)
            )

            self.wait(1.2)

            self.play(
                FadeOut(group)
            )

        self.play(FadeOut(heading))

        # ==========================================
        # PART 5: TAYLOR FORMULA
        # ==========================================

        heading = Text(
            "The Taylor Series",
            font_size=42,
            color=BLUE
        ).to_edge(UP)

        self.play(Write(heading))

        # Build the formula term by term

        terms = VGroup(
            MathTex(r"f(a)", color=BLUE),
            MathTex(r"+f'(a)(x-a)", color=GREEN),
            MathTex(
                r"+\frac{f''(a)}{2!}(x-a)^2",
                color=YELLOW
            ),
            MathTex(
                r"+\frac{f'''(a)}{3!}(x-a)^3",
                color=RED
            ),
            MathTex(r"+\cdots")
        ).arrange(
            DOWN,
            buff=0.3
        )

        for term in terms:
            self.play(
                Write(term),
                run_time=0.9
            )

        self.wait(2)

        # General Taylor formula

        general_formula = MathTex(
            r"f(x)=\sum_{n=0}^{\infty}"
            r"\frac{f^{(n)}(a)}{n!}(x-a)^n",
            font_size=39
        )

        self.play(
            FadeOut(terms),
            Write(general_formula)
        )

        self.wait(2)

        # Maclaurin series

        maclaurin = MathTex(
            r"a=0",
            r"\quad\Rightarrow\quad",
            r"f(x)=\sum_{n=0}^{\infty}"
            r"\frac{f^{(n)}(0)}{n!}x^n",
            font_size=35
        )

        self.play(
            Transform(
                general_formula,
                maclaurin
            )
        )

        self.wait(2)

        self.play(
            FadeOut(general_formula),
            FadeOut(heading)
        )

        # ==========================================
        # PART 6: INTRODUCE THE FUNCTION
        # ==========================================

        heading = Text(
            "Let's see it in action",
            font_size=40,
            color=YELLOW
        ).to_edge(UP)

        function_label = MathTex(
            r"f(x)=\sin(x)",
            color=BLUE,
            font_size=36
        ).next_to(heading, DOWN)

        self.play(
            Write(heading),
            Write(function_label)
        )

        # Coordinate axes

        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[-2, 2, 1],
            x_length=10.5,
            y_length=4.8,
            axis_config={
                "color": GREY_B,
                "include_numbers": True
            }
        ).shift(DOWN * 0.55)

        self.play(Create(axes))

        # Sine curve

        sine = axes.plot(
            lambda x: np.sin(x),
            x_range=[-4, 4],
            color=BLUE,
            stroke_width=4
        )

        self.play(
            Create(sine),
            run_time=2.5
        )

        self.wait(2)

        self.play(FadeOut(function_label))

        # ==========================================
        # PART 7: FIRST APPROXIMATION
        # ==========================================

        explanation = Text(
            "Near zero, sin(x) behaves approximately like x.",
            font_size=23,
            color=WHITE
        ).to_edge(UP)

        self.play(Write(explanation))

        formula = MathTex(
            r"P_1(x)=x",
            color=YELLOW,
            font_size=34
        ).to_corner(UR)

        current_graph = axes.plot(
            lambda x: x,
            x_range=[-2.8, 2.8],
            color=YELLOW,
            stroke_width=4
        )

        self.play(
            Write(formula),
            Create(current_graph),
            run_time=2
        )

        self.wait(2)
        self.play(FadeOut(explanation))

        # ==========================================
        # PART 8: ADD MORE POLYNOMIAL TERMS
        # ==========================================

        approximations = [
            (
                lambda x: x - x**3 / 6,
                r"P_3(x)=x-\frac{x^3}{3!}",
                GREEN
            ),
            (
                lambda x: (
                    x - x**3 / 6
                    + x**5 / 120
                ),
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
                RED
            )
        ]

        for func, expression, color in approximations:

            new_graph = axes.plot(
                func,
                x_range=[-2.8, 2.8],
                color=color,
                stroke_width=4
            )

            new_formula = MathTex(
                expression,
                color=color,
                font_size=30
            ).to_corner(UR)

            self.play(
                Transform(
                    current_graph,
                    new_graph
                ),
                Transform(
                    formula,
                    new_formula
                ),
                run_time=2.5
            )

            self.wait(1.5)

        # ==========================================
        # PART 9: COMPARE THE CURVES
        # ==========================================

        self.play(
            current_graph.animate.set_color(YELLOW)
        )

        legend = VGroup(
            Dot(color=BLUE),
            Text("sin(x)", font_size=22),
            Dot(color=YELLOW),
            Text(
                "Taylor approximation",
                font_size=22
            )
        ).arrange(
            RIGHT,
            buff=0.25
        ).to_edge(DOWN)

        self.play(FadeIn(legend))

        self.wait(3)

        # ==========================================
        # PART 10: APPROXIMATION ERROR
        # ==========================================

        self.play(
            FadeOut(heading),
            FadeOut(formula),
            FadeOut(legend),
            FadeOut(current_graph),
            FadeOut(sine),
            FadeOut(axes)
        )

        heading = Text(
            "Why does this matter?",
            font_size=42,
            color=BLUE
        ).to_edge(UP)

        self.play(Write(heading))

        applications = VGroup(
            Text(
                "Physics and motion",
                font_size=30
            ),
            Text(
                "Engineering calculations",
                font_size=30
            ),
            Text(
                "Computer simulations",
                font_size=30
            ),
            Text(
                "Numerical methods",
                font_size=30
            )
        ).arrange(
            DOWN,
            buff=0.5
        )

        for application in applications:
            self.play(
                FadeIn(application, shift=RIGHT)
            )
            self.wait(0.8)

        self.wait(1)

        self.play(
            FadeOut(applications),
            FadeOut(heading)
        )

        # ==========================================
        # PART 11: CONCLUSION
        # ==========================================

        final = Text(
            "Complex curves can be approximated",
            font_size=32
        )

        final2 = Text(
            "using simple polynomial terms.",
            font_size=35,
            color=YELLOW
        ).next_to(
            final,
            DOWN,
            buff=0.45
        )

        self.play(Write(final))
        self.play(Write(final2))

        self.wait(2)

        self.play(
            FadeOut(final),
            FadeOut(final2)
        )

        thanks = Text(
            "Thank You",
            font_size=52,
            color=BLUE
        )

        self.play(
            FadeIn(thanks, scale=1.5)
        )

        self.wait(3)
