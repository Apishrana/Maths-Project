from manim import *
import numpy as np
import math

config.background_color = "#080D1A"


class TaylorApproximation(Scene):

    BLUE = "#45B7FF"
    GREEN = "#06D6A0"
    YELLOW = "#FFD166"
    RED = "#EF476F"
    WHITE = "#F5F5F5"

    # ==========================================
    # REUSABLE GRAPH ANIMATION
    # ==========================================

    def show_example(
        self,
        title_text,
        function_tex,
        function,
        x_range,
        y_range,
        plot_range,
        approximations,
        center=0,
        center_tex=r"a=0",
    ):

        BLUE = self.BLUE
        YELLOW = self.YELLOW

        title = Text(title_text, font_size=34, color=YELLOW).to_edge(UP, buff=0.35)

        function_label = (
            MathTex(function_tex, color=BLUE, font_size=34)
            .to_corner(UL, buff=0.65)
            .shift(DOWN * 0.75)
        )

        center_label = (
            MathTex(center_tex, color=RED, font_size=27)
            .to_corner(UR, buff=0.65)
            .shift(DOWN * 0.75)
        )

        axes = Axes(
            x_range=[x_range[0], x_range[1], 1],
            y_range=[y_range[0], y_range[1], 1],
            x_length=10,
            y_length=4.6,
            axis_config={"color": GREY_B, "include_numbers": True, "font_size": 22},
        ).shift(DOWN * 0.55)

        # Highlight the expansion point

        center_line = DashedLine(
            axes.c2p(center, y_range[0]),
            axes.c2p(center, y_range[1]),
            color=RED,
            dash_length=0.08,
        )

        center_dot = Dot(axes.c2p(center, function(center)), color=RED, radius=0.09)

        center_dot.set_z_index(5)

        # Original function

        original_graph = axes.plot(
            function, x_range=plot_range, color=BLUE, stroke_width=4
        )

        self.play(
            FadeIn(title, shift=DOWN),
            FadeIn(function_label),
            FadeIn(center_label),
            run_time=1,
        )

        self.play(Create(axes), run_time=1.5)

        self.play(Create(original_graph), run_time=2)

        self.play(Create(center_line), FadeIn(center_dot), run_time=0.8)

        self.wait(0.7)

        # First polynomial

        first_func, first_formula, first_color = approximations[0]

        current_graph = axes.plot(
            first_func, x_range=plot_range, color=first_color, stroke_width=4
        )

        current_formula = (
            MathTex(first_formula, color=first_color, font_size=29)
            .scale(0.75)
            .to_corner(DR, buff=0.45)
        )

        self.play(
            Create(current_graph), FadeIn(current_formula, shift=UP), run_time=1.8
        )

        self.wait(1)

        # Add polynomial terms progressively

        for func, formula, color in approximations[1:]:

            new_graph = axes.plot(func, x_range=plot_range, color=color, stroke_width=4)

            new_formula = (
                MathTex(formula, color=color, font_size=29)
                .scale(0.75)
                .to_corner(DR, buff=0.45)
            )

            self.play(
                Transform(current_graph, new_graph),
                Transform(current_formula, new_formula),
                run_time=2,
            )

            self.wait(1)

        # Highlight the final comparison

        legend = (
            VGroup(
                Dot(color=BLUE),
                Text("Original function", font_size=19),
                Dot(color=YELLOW),
                Text("Polynomial approximation", font_size=19),
            )
            .arrange(RIGHT, buff=0.2)
            .to_edge(DOWN, buff=0.2)
        )

        self.play(FadeIn(legend, shift=UP), Indicate(center_dot, color=RED))

        self.wait(2)

        # Clean transition

        self.play(
            *[
                FadeOut(mob)
                for mob in [
                    title,
                    function_label,
                    center_label,
                    axes,
                    original_graph,
                    center_line,
                    center_dot,
                    current_graph,
                    current_formula,
                    legend,
                ]
            ],
            run_time=1.2,
        )

    # ==========================================
    # MAIN VIDEO
    # ==========================================

    def construct(self):

        BLUE = self.BLUE
        GREEN = self.GREEN
        YELLOW = self.YELLOW
        RED = self.RED

        # ==========================================
        # 1. INTRODUCTION
        # ==========================================

        title = Text("Taylor Approximation", font_size=52, color=BLUE)

        subtitle = Text(
            "How simple polynomials imitate complex curves", font_size=24, color=GREY_A
        ).next_to(title, DOWN, buff=0.4)

        self.play(FadeIn(title, scale=0.8), run_time=1.5)

        self.play(Write(subtitle), run_time=1.5)

        self.wait(2)

        self.play(FadeOut(title), FadeOut(subtitle))

            
        # ==========================================
        # PART 2: THE PROBLEM — CINEMATIC INTRO
        # ==========================================

        # Heading
        heading = Text(
            "THE CHALLENGE",
            font_size=25,
            color=GREY_B
        ).to_edge(UP, buff=0.45)

        main_text = Text(
            "What if we could recreate a curve",
            font_size=35
        ).next_to(heading, DOWN, buff=0.35)

        highlight = Text(
            "using something much simpler?",
            font_size=35,
            color=YELLOW
        ).next_to(main_text, DOWN, buff=0.2)

        self.play(
            FadeIn(heading, shift=DOWN),
            run_time=0.8
        )

        self.play(Write(main_text), run_time=1.3)
        self.play(Write(highlight), run_time=1.2)

        self.wait(1)

        # ------------------------------------------
        # Create a mysterious function graph
        # ------------------------------------------

        self.play(
            FadeOut(main_text),
            FadeOut(highlight),
            run_time=0.6
        )

        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[-2, 2, 1],
            x_length=8.5,
            y_length=3.7,
            axis_config={
                "color": GREY_B,
                "include_numbers": False,
                "stroke_width": 2
            }
        ).shift(DOWN * 0.35)

        # A smooth but more interesting curve
        def mysterious_function(x):
            return (
                0.65 * np.sin(1.5 * x)
                + 0.12 * x**2
                - 0.3
            )

        curve = axes.plot(
            mysterious_function,
            x_range=[-3, 3],
            color=BLUE,
            stroke_width=5
        )

        curve_label = MathTex(
            r"f(x)",
            color=BLUE,
            font_size=38
        ).next_to(
            axes.c2p(2.5, mysterious_function(2.5)),
            UP,
            buff=0.2
        )

        self.play(
            Create(axes),
            run_time=1.2
        )

        self.play(
            Create(curve),
            run_time=3,
            rate_func=smooth
        )

        self.play(
            FadeIn(curve_label, scale=1.3)
        )

        self.wait(1)

        # ------------------------------------------
        # Move a point along the curve
        # ------------------------------------------

        tracker = ValueTracker(-3)

        moving_dot = always_redraw(
            lambda: Dot(
                axes.c2p(
                    tracker.get_value(),
                    mysterious_function(tracker.get_value())
                ),
                color=YELLOW,
                radius=0.085
            )
        )

        self.play(FadeIn(moving_dot))

        self.play(
            tracker.animate.set_value(3),
            run_time=3,
            rate_func=linear
        )

        self.wait(0.5)

        # ------------------------------------------
        # Introduce the challenge
        # ------------------------------------------

        question = Text(
            "Can we recreate this shape",
            font_size=31
        ).to_edge(DOWN, buff=1.05)

        question2 = Text(
            "using simple polynomial terms?",
            font_size=31,
            color=YELLOW
        ).next_to(question, DOWN, buff=0.2)

        self.play(
            FadeIn(question, shift=UP),
            run_time=0.8
        )

        self.play(
            Write(question2),
            run_time=1.2
        )

        self.wait(2)

        # ------------------------------------------
        # Reveal the building blocks
        # ------------------------------------------

        self.play(
            FadeOut(moving_dot),
            FadeOut(curve_label),
            FadeOut(question),
            FadeOut(question2),
            run_time=0.7
        )

        blocks = VGroup(
            MathTex(r"1", color=BLUE),
            MathTex(r"x", color=GREEN),
            MathTex(r"x^2", color=YELLOW),
            MathTex(r"x^3", color=RED),
            MathTex(r"\cdots", color=WHITE)
        ).arrange(
            RIGHT,
            buff=0.65
        ).scale(1.3).to_edge(DOWN, buff=0.75)

        self.play(
            LaggedStart(
                *[FadeIn(block, shift=UP) for block in blocks],
                lag_ratio=0.3
            ),
            run_time=2
        )

        self.wait(1.5)

        # Transition to polynomial explanation
        self.play(
            FadeOut(heading),
            FadeOut(axes),
            FadeOut(curve),
            FadeOut(blocks),
            run_time=1.2
        )

        # ==========================================
        # 3. POLYNOMIAL STRUCTURE
        # ==========================================

        heading = Text(
            "A polynomial is built from simple powers", font_size=34
        ).to_edge(UP)

        self.play(Write(heading))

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
            font_size=48,
        )

        polynomial[1].set_color(BLUE)
        polynomial[3].set_color(GREEN)
        polynomial[5].set_color(YELLOW)
        polynomial[7].set_color(RED)

        self.play(Write(polynomial), run_time=2)

        explanations = VGroup(
            Text("Constant term", color=BLUE, font_size=27),
            Text("Linear term", color=GREEN, font_size=27),
            Text("Quadratic term", color=YELLOW, font_size=27),
            Text("Higher powers", color=RED, font_size=27),
        ).arrange(DOWN, buff=0.3)

        explanations.next_to(polynomial, DOWN, buff=0.65)

        for item in explanations:

            self.play(FadeIn(item, shift=UP), run_time=0.6)

            self.wait(0.5)

        self.wait(1.5)

        self.play(FadeOut(heading), FadeOut(polynomial), FadeOut(explanations))

        # ==========================================
        # 4. DERIVATIVES
        # ==========================================

        heading = Text(
            "How do we make the approximation accurate?", font_size=32
        ).to_edge(UP)

        self.play(Write(heading))

        derivative_data = [
            (r"f(a)", "Function height", BLUE),
            (r"f'(a)", "Slope", GREEN),
            (r"f''(a)", "Curvature", YELLOW),
            (r"f'''(a)", "Higher-order behaviour", RED),
        ]

        for formula, description, color in derivative_data:

            equation = MathTex(formula, color=color, font_size=45)

            desc = Text(description, font_size=28)

            group = VGroup(equation, desc).arrange(RIGHT, buff=0.8)

            self.play(FadeIn(group, shift=RIGHT), run_time=0.8)

            self.play(Circumscribe(equation, color=color), run_time=0.8)

            self.wait(0.6)
            self.play(FadeOut(group))

        self.play(FadeOut(heading))

        # ==========================================
        # 5. TAYLOR FORMULA
        # ==========================================

        heading = Text("The Taylor Series", font_size=43, color=BLUE).to_edge(UP)

        self.play(Write(heading))

        terms = VGroup(
            MathTex(r"f(a)", color=BLUE),
            MathTex(r"+f'(a)(x-a)", color=GREEN),
            MathTex(r"+\frac{f''(a)}{2!}(x-a)^2", color=YELLOW),
            MathTex(r"+\frac{f'''(a)}{3!}(x-a)^3", color=RED),
            MathTex(r"+\cdots"),
        ).arrange(DOWN, buff=0.3)

        for term in terms:

            self.play(Write(term), run_time=0.8)

        self.wait(1.5)

        general_formula = MathTex(
            r"f(x)=\sum_{n=0}^{\infty}" r"\frac{f^{(n)}(a)}{n!}(x-a)^n", font_size=39
        )

        self.play(FadeOut(terms), Write(general_formula))

        self.wait(2)

        maclaurin = MathTex(
            r"a=0",
            r"\quad\Rightarrow\quad",
            r"f(x)=\sum_{n=0}^{\infty}" r"\frac{f^{(n)}(0)}{n!}x^n",
            font_size=34,
        )

        self.play(Transform(general_formula, maclaurin))

        self.wait(2)

        self.play(FadeOut(general_formula), FadeOut(heading))

        # ==========================================
        # 6. EXAMPLE 1: SINE
        # ==========================================

        self.show_example(
            title_text="Example 1: Sine Function",
            function_tex=r"f(x)=\sin x",
            function=lambda x: np.sin(x),
            x_range=(-4, 4),
            y_range=(-2, 2),
            plot_range=(-3.3, 3.3),
            approximations=[
                (lambda x: x, r"P_1(x)=x", GREEN),
                (lambda x: x - x**3 / 6, r"P_3(x)=x-\frac{x^3}{3!}", YELLOW),
                (
                    lambda x: x - x**3 / 6 + x**5 / 120,
                    r"P_5(x)=x-\frac{x^3}{3!}+\frac{x^5}{5!}",
                    GREEN,
                ),
                (
                    lambda x: (x - x**3 / 6 + x**5 / 120 - x**7 / 5040),
                    r"P_7(x)=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\frac{x^7}{7!}",
                    YELLOW,
                ),
            ],
        )

        # ==========================================
        # 7. EXAMPLE 2: EXPONENTIAL
        # ==========================================

        self.show_example(
            title_text="Example 2: Exponential Function",
            function_tex=r"f(x)=e^x",
            function=lambda x: np.exp(x),
            x_range=(-2, 2),
            y_range=(-1, 8),
            plot_range=(-2, 2),
            approximations=[
                (lambda x: 1, r"P_0(x)=1", GREEN),
                (lambda x: 1 + x, r"P_1(x)=1+x", YELLOW),
                (lambda x: 1 + x + x**2 / 2, r"P_2(x)=1+x+\frac{x^2}{2!}", GREEN),
                (
                    lambda x: (1 + x + x**2 / 2 + x**3 / 6 + x**4 / 24),
                    r"P_4(x)=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\frac{x^4}{4!}",
                    YELLOW,
                ),
                (
                    lambda x: sum(x**n / math.factorial(n) for n in range(7)),
                    r"P_6(x)=\sum_{n=0}^{6}\frac{x^n}{n!}",
                    GREEN,
                ),
            ],
        )

        # ==========================================
        # 8. EXAMPLE 3: SQUARE ROOT
        # ==========================================

        self.show_example(
            title_text="Example 3: Square Root Function",
            function_tex=r"f(x)=\sqrt{x}",
            function=lambda x: np.sqrt(x),
            x_range=(0, 2),
            y_range=(0, 2),
            plot_range=(0, 2),
            center=1,
            center_tex=r"a=1",
            approximations=[
                (lambda x: 1, r"P_0(x)=1", GREEN),
                (lambda x: 1 + (x - 1) / 2, r"P_1(x)=1+\frac{x-1}{2}", YELLOW),
                (
                    lambda x: (1 + (x - 1) / 2 - (x - 1) ** 2 / 8),
                    r"P_2(x)=1+\frac{x-1}{2}-\frac{(x-1)^2}{8}",
                    GREEN,
                ),
                (
                    lambda x: (1 + (x - 1) / 2 - (x - 1) ** 2 / 8 + (x - 1) ** 3 / 16),
                    r"P_3(x)=1+\frac{x-1}{2}-\frac{(x-1)^2}{8}+\frac{(x-1)^3}{16}",
                    YELLOW,
                ),
            ],
        )

        # ==========================================
        # 9. WHY THE CENTER MATTERS
        # ==========================================

        heading = Text(
            "Taylor approximations are local", font_size=38, color=YELLOW
        ).to_edge(UP)

        message = VGroup(
            Text("The approximation is usually most accurate", font_size=27),
            Text("near its expansion point.", font_size=30, color=GREEN),
        ).arrange(DOWN, buff=0.35)

        self.play(Write(heading))

        self.play(
            LaggedStart(*[FadeIn(item, shift=UP) for item in message], lag_ratio=0.7)
        )

        self.wait(2)

        self.play(FadeOut(heading), FadeOut(message))

        # ==========================================
        # 10. APPLICATIONS
        # ==========================================

        heading = Text("Where is it used?", font_size=43, color=BLUE).to_edge(UP)

        self.play(Write(heading))

        applications = [
            "Physics and motion",
            "Engineering calculations",
            "Computer simulations",
            "Numerical methods",
        ]

        for application in applications:

            item = Text(application, font_size=31)

            self.play(FadeIn(item, shift=RIGHT))

            self.wait(0.7)
            self.play(FadeOut(item))

        self.play(FadeOut(heading))

        # ==========================================
        # 11. CONCLUSION
        # ==========================================

        final = Text("Complex curves...", font_size=40)

        final2 = Text(
            "approximated using simple polynomials.", font_size=33, color=YELLOW
        ).next_to(final, DOWN, buff=0.4)

        self.play(Write(final))
        self.play(Write(final2))

        self.wait(2)

        self.play(FadeOut(final), FadeOut(final2))

        thanks = Text("Thank You", font_size=55, color=BLUE)

        self.play(FadeIn(thanks, scale=1.5))

        self.wait(3)
