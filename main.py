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

        center_line = DashedLine(
            axes.c2p(center, y_range[0]),
            axes.c2p(center, y_range[1]),
            color=RED,
            dash_length=0.08,
        )

        center_dot = Dot(axes.c2p(center, function(center)), color=RED, radius=0.09)
        center_dot.set_z_index(5)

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

        # Legend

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
        # 2. THE HISTORY BEHIND TAYLOR SERIES
        # ==========================================

        # Scene 1: Introduce Brook Taylor

        history_title = Text("A little history...", font_size=43, color=BLUE).to_edge(
            UP, buff=0.45
        )

        self.play(Write(history_title), run_time=1.2)

        # Brook Taylor portrait
        brook_image = ImageMobject("assets/Brook.png")
        brook_image.scale_to_fit_height(4.5)
        brook_image.move_to(LEFT * 3.5 + DOWN * 0.2)

        self.play(FadeIn(brook_image, scale=0.95), run_time=1.2)

        # Name and details
        name = Text("Brook Taylor", font_size=39, color=YELLOW).shift(
            RIGHT * 2 + UP * 0.45
        )

        dates = Text("1685 – 1731", font_size=27, color=GREY_A).next_to(
            name, DOWN, buff=0.25
        )

        description = Text("English mathematician", font_size=25).next_to(
            dates, DOWN, buff=0.55
        )

        self.play(Write(name), run_time=1.2)
        self.play(FadeIn(dates, shift=UP), run_time=0.8)
        self.play(Write(description), run_time=1.2)

        self.wait(2)

        self.play(
            FadeOut(history_title),
            FadeOut(brook_image),
            FadeOut(name),
            FadeOut(dates),
            FadeOut(description),
            run_time=0.8,
        )
        # ==========================================
        # SCENE 2: HISTORICAL PUBLICATION
        # ==========================================

        book_title = Text(
            "The publication",
            font_size=39,
            color=YELLOW
        ).to_edge(UP, buff=0.5)

        # Methodus book cover
        methodus_image = ImageMobject("assets/Methodus.png")
        methodus_image.scale_to_fit_height(4.5)
        methodus_image.move_to(LEFT * 3.5 + DOWN * 0.2)

        publication_info = VGroup(
            Text("1715", font_size=48, color=GREEN),
            Text(
                "Methodus Incrementorum\nDirecta et Inversa",
                font_size=25,
                line_spacing=0.7,
            ),
            Text(
                "Taylor published his work\ncontaining his famous theorem.",
                font_size=23,
                color=GREY_A,
                line_spacing=0.7,
            ),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT)

        publication_info.shift(RIGHT * 2.1 + DOWN * 0.2)

        self.play(Write(book_title), run_time=1)
        self.play(FadeIn(methodus_image, scale=0.95), run_time=1.2)

        self.play(Write(publication_info[0]), run_time=1)
        self.play(FadeIn(publication_info[1], shift=UP), run_time=1.2)
        self.play(FadeIn(publication_info[2], shift=UP), run_time=1.2)

        self.wait(2)

        # ==========================================
        # SCENE 3: THE MATHEMATICAL IDEA
        # ==========================================

        idea_title = Text(
            "The big idea",
            font_size=38,
            color=GREEN
        ).to_edge(UP, buff=0.5)

        idea = VGroup(
            Text("Could we recreate a function", font_size=29),
            Text(
                "using its derivatives at one point?",
                font_size=29,
                color=YELLOW
            ),
        ).arrange(DOWN, buff=0.3)

        self.play(
            FadeOut(book_title),
            FadeOut(methodus_image),
            FadeOut(publication_info),
            run_time=0.8,
        )

        self.play(Write(idea_title), run_time=1)

        self.play(
            LaggedStart(
                *[FadeIn(line, shift=UP) for line in idea],
                lag_ratio=0.6
            ),
            run_time=2,
        )

        # Reveal derivatives
        derivative_idea = MathTex(
            r"f(a),\quad f'(a),\quad f''(a),\quad f'''(a),\ldots",
            font_size=39
        ).next_to(idea, DOWN, buff=0.8)

        derivative_idea[0][0:5].set_color(BLUE)

        self.play(Write(derivative_idea), run_time=2)
        self.wait(2)

        # Clear mathematical idea
        self.play(
            FadeOut(idea_title),
            FadeOut(idea),
            FadeOut(derivative_idea),
            run_time=0.8,
        )

        # Scene 4: Other mathematicians and timeline

        # self.play(
        #     FadeOut(book_title),
        #     FadeOut(methodus_image),
        #     FadeOut(publication_info),
        #     run_time=0.8,
        # )

        timeline_title = Text(
            "The idea evolved over time", font_size=37, color=BLUE
        ).to_edge(UP, buff=0.5)

        timeline = Line(
            LEFT * 5.5 + DOWN * 0.5,
            RIGHT * 5.5 + DOWN * 0.5,
            color=GREY_B,
            stroke_width=4,
        )

        self.play(Write(timeline_title))
        self.play(Create(timeline), run_time=1.5)

        events = [
            ("1712", "Taylor describes\nan early version"),
            ("1715", "Taylor publishes\nhis theorem"),
            ("1772", "Lagrange highlights\nits importance"),
        ]

        positions = [-4.5, 0, 4.5]

        event_groups = VGroup()

        for (year, event), x in zip(events, positions):

            dot = Dot(point=np.array([x, -0.5, 0]), color=YELLOW, radius=0.11)

            year_text = Text(year, font_size=34, color=YELLOW).next_to(
                dot, UP, buff=0.35
            )

            event_text = Text(event, font_size=20, line_spacing=0.7).next_to(
                dot, DOWN, buff=0.45
            )

            event_group = VGroup(dot, year_text, event_text)
            event_groups.add(event_group)

        for event_group in event_groups:
            self.play(FadeIn(event_group, shift=UP), run_time=1)
            self.wait(0.7)

        self.wait(2)

        # Scene 5: Transition back to mathematics

        final_history = Text(
            "And that is how the idea became a tool of calculus.",
            font_size=29,
            color=GREEN,
        ).move_to(ORIGIN)

        self.play(
            FadeOut(timeline_title),
            FadeOut(timeline),
            FadeOut(event_groups),
            run_time=0.8,
        )

        self.play(Write(final_history), run_time=2)
        self.wait(2)

        self.play(FadeOut(final_history), run_time=1)

        # ==========================================
        # 2. THE PROBLEM — CINEMATIC INTRO
        # ==========================================

        heading = Text("THE CHALLENGE", font_size=25, color=GREY_B).to_edge(
            UP, buff=0.45
        )

        main_text = Text("What if we could recreate a curve", font_size=35).next_to(
            heading, DOWN, buff=0.35
        )

        highlight = Text(
            "using something much simpler?", font_size=35, color=YELLOW
        ).next_to(main_text, DOWN, buff=0.2)

        self.play(FadeIn(heading, shift=DOWN), run_time=0.8)
        self.play(Write(main_text), run_time=1.3)
        self.play(Write(highlight), run_time=1.2)
        self.wait(1)

        self.play(FadeOut(main_text), FadeOut(highlight), run_time=0.6)

        axes = Axes(
            x_range=[-3, 3, 1],
            y_range=[-2, 2, 1],
            x_length=8.5,
            y_length=3.7,
            axis_config={"color": GREY_B, "include_numbers": False, "stroke_width": 2},
        ).shift(DOWN * 0.35)

        def mysterious_function(x):
            return 0.65 * np.sin(1.5 * x) + 0.12 * x**2 - 0.3

        curve = axes.plot(
            mysterious_function, x_range=[-3, 3], color=BLUE, stroke_width=5
        )

        curve_label = MathTex(r"f(x)", color=BLUE, font_size=38).next_to(
            axes.c2p(2.5, mysterious_function(2.5)), UP, buff=0.2
        )

        self.play(Create(axes), run_time=1.2)
        self.play(Create(curve), run_time=3, rate_func=smooth)
        self.play(FadeIn(curve_label, scale=1.3))
        self.wait(1)

        tracker = ValueTracker(-3)

        moving_dot = always_redraw(
            lambda: Dot(
                axes.c2p(tracker.get_value(), mysterious_function(tracker.get_value())),
                color=YELLOW,
                radius=0.085,
            )
        )

        self.play(FadeIn(moving_dot))
        self.play(tracker.animate.set_value(3), run_time=3, rate_func=linear)
        self.wait(0.5)

        question = Text("Can we recreate this shape", font_size=31).to_edge(
            DOWN, buff=1.05
        )

        question2 = Text(
            "using simple polynomial terms?", font_size=31, color=YELLOW
        ).next_to(question, DOWN, buff=0.2)

        self.play(FadeIn(question, shift=UP), run_time=0.8)
        self.play(Write(question2), run_time=1.2)
        self.wait(2)

        blocks = (
            VGroup(
                MathTex(r"1", color=BLUE),
                MathTex(r"x", color=GREEN),
                MathTex(r"x^2", color=YELLOW),
                MathTex(r"x^3", color=RED),
                MathTex(r"\cdots", color=WHITE),
            )
            .arrange(RIGHT, buff=0.65)
            .scale(1.3)
            .to_edge(DOWN, buff=0.75)
        )

        self.play(
            FadeOut(moving_dot),
            FadeOut(curve_label),
            FadeOut(question),
            FadeOut(question2),
            run_time=0.7,
        )

        self.play(
            LaggedStart(*[FadeIn(block, shift=UP) for block in blocks], lag_ratio=0.3),
            run_time=2,
        )

        self.wait(1.5)

        self.play(
            FadeOut(heading),
            FadeOut(axes),
            FadeOut(curve),
            FadeOut(blocks),
            run_time=1.2,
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
        # 4. DERIVATIVES — CUMULATIVE ANIMATION
        # ==========================================

        heading = Text(
            "How do we make the approximation accurate?", font_size=32
        ).to_edge(UP, buff=0.4)

        self.play(Write(heading))

        derivative_data = [
            (r"f(a)", "Function height", BLUE),
            (r"f'(a)", "Slope", GREEN),
            (r"f''(a)", "Curvature", YELLOW),
            (r"f'''(a)", "Higher-order behaviour", RED),
        ]

        rows = VGroup()

        for formula, description, color in derivative_data:
            equation = MathTex(formula, color=color, font_size=45)
            desc = Text(description, font_size=28, color=WHITE)
            row = VGroup(equation, desc).arrange(RIGHT, buff=0.8, aligned_edge=DOWN)
            rows.add(row)

        rows.arrange(DOWN, buff=0.55, aligned_edge=LEFT)
        rows.move_to(ORIGIN).shift(DOWN * 0.25)

        for row in rows:
            self.play(FadeIn(row, shift=RIGHT), run_time=0.9)
            self.play(
                Circumscribe(row[0], color=row[0].get_color(), fade_out=True),
                run_time=0.7,
            )
            self.wait(0.4)

        self.wait(2)

        self.play(FadeOut(heading), FadeOut(rows), run_time=1)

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

        self.play(FadeOut(terms), run_time=1)
        self.wait(0.4)
        self.play(Write(general_formula), run_time=2)
        self.wait(2)

        self.play(FadeOut(general_formula), FadeOut(heading))

        # ==========================================
        # 6. EXAMPLE 1: EXPONENTIAL + CALCULATION
        # ==========================================

        heading = Text(
            "Example 1: Exponential Function", font_size=38, color=YELLOW
        ).to_edge(UP, buff=0.4)

        self.play(Write(heading), run_time=1.2)

        # Step 1: Original function

        function_eq = MathTex(r"f(x)=e^x", font_size=42, color=BLUE)

        self.play(Write(function_eq), run_time=1.2)
        self.wait(0.8)

        # Step 2: Derivatives

        derivatives = VGroup(
            MathTex(r"f(x)=e^x", font_size=32),
            MathTex(r"f'(x)=e^x", font_size=32),
            MathTex(r"f''(x)=e^x", font_size=32),
            MathTex(r"f'''(x)=e^x", font_size=32),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)

        derivatives.move_to(LEFT * 3.1 + DOWN * 0.6)

        derivative_label = Text("Differentiate:", font_size=25, color=GREEN).next_to(
            derivatives, UP, aligned_edge=LEFT, buff=0.35
        )

        self.play(FadeOut(function_eq), FadeIn(derivative_label), run_time=0.7)

        for derivative in derivatives:
            self.play(Write(derivative), run_time=0.7)

        self.wait(1)

        # Step 3: Evaluate at a = 0

        evaluation = VGroup(
            MathTex(r"f(0)=1", font_size=34, color=BLUE),
            MathTex(r"f'(0)=1", font_size=34, color=GREEN),
            MathTex(r"f''(0)=1", font_size=34, color=YELLOW),
            MathTex(r"f'''(0)=1", font_size=34, color=RED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)

        evaluation.move_to(RIGHT * 3.2 + DOWN * 0.6)

        evaluation_label = Text("At a = 0:", font_size=25, color=YELLOW).next_to(
            evaluation, UP, aligned_edge=LEFT, buff=0.35
        )

        self.play(FadeIn(evaluation_label, shift=UP), run_time=0.8)

        for value in evaluation:
            self.play(Write(value), run_time=0.7)

        self.wait(1.5)

        # Step 4: Construct Taylor polynomial

        self.play(
            FadeOut(derivative_label),
            FadeOut(derivatives),
            FadeOut(evaluation_label),
            FadeOut(evaluation),
            run_time=0.8,
        )

        formula_heading = Text(
            "Substitute into Taylor's formula", font_size=30, color=GREEN
        ).to_edge(UP, buff=1.3)

        formula = MathTex(
            r"P_3(x)=",
            r"1",
            r"+x",
            r"+\frac{x^2}{2!}",
            r"+\frac{x^3}{3!}",
            font_size=43,
        ).arrange(RIGHT, buff=0.15)

        formula[1].set_color(BLUE)
        formula[2].set_color(GREEN)
        formula[3].set_color(YELLOW)
        formula[4].set_color(RED)

        formula.move_to(ORIGIN)

        self.play(Write(formula_heading))
        self.play(Write(formula), run_time=2)

        self.wait(1.5)

        # Step 5: Calculate at x = 0.5

        self.play(FadeOut(formula_heading), FadeOut(formula), run_time=0.7)

        calculation_title = Text(
            "Let's approximate e^0.5", font_size=35, color=YELLOW
        ).to_edge(UP, buff=1.3)

        calculations = [
            r"P_3(0.5)=1+0.5+\frac{0.5^2}{2!}+\frac{0.5^3}{3!}",
            r"=1+0.5+0.125+0.020833",
            r"=\boxed{1.645833}",
        ]

        calculation_group = VGroup(
            *[MathTex(expression, font_size=34) for expression in calculations]
        ).arrange(DOWN, buff=0.65)

        calculation_group.move_to(ORIGIN)

        self.play(Write(calculation_title))
        self.play(Write(calculation_group[0]), run_time=2)
        self.wait(0.8)

        self.play(Write(calculation_group[1]), run_time=1.5)
        self.wait(0.8)

        self.play(Write(calculation_group[2]), run_time=1.5)

        self.wait(1.5)

        # Compare with actual value

        actual_value = MathTex(
            r"e^{0.5}\approx1.648721", font_size=36, color=GREEN
        ).next_to(calculation_group, DOWN, buff=0.7)

        self.play(Write(actual_value), run_time=1.5)

        self.wait(2)

        self.play(
            FadeOut(heading),
            FadeOut(calculation_title),
            FadeOut(calculation_group),
            FadeOut(actual_value),
            run_time=1,
        )

        # Step 6: Graph animation

        self.show_example(
            title_text="Example 1: Exponential Function",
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
                    lambda x: 1 + x + x**2 / 2 + x**3 / 6 + x**4 / 24,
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
        # 7. EXAMPLE 2: SINE
        # ==========================================

        self.show_example(
            title_text="Example 2: Sine Function",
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
                    lambda x: x - x**3 / 6 + x**5 / 120 - x**7 / 5040,
                    r"P_7(x)=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\frac{x^7}{7!}",
                    YELLOW,
                ),
            ],
        )

        # ==========================================
        # 8. WHY THE CENTER MATTERS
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
        # 9. APPLICATIONS — CUMULATIVE ANIMATION
        # ==========================================

        heading = Text("Where is it used?", font_size=43, color=BLUE).to_edge(UP)

        self.play(Write(heading))

        applications = [
            "Physics and motion",
            "Engineering calculations",
            "Computer simulations",
            "Numerical methods",
        ]

        application_rows = VGroup()

        for application in applications:
            item = Text(application, font_size=31)
            application_rows.add(item)

        application_rows.arrange(DOWN, aligned_edge=ORIGIN, buff=0.55)
        application_rows.move_to(ORIGIN).shift(DOWN * 0.2)

        for item in application_rows:
            self.play(FadeIn(item, shift=RIGHT), run_time=0.8)
            self.wait(0.7)

        self.wait(2)

        self.play(FadeOut(heading), FadeOut(application_rows))

        # ==========================================
        # 10. CONCLUSION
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
