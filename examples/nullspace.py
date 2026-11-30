import numpy as np
from manim import *


class NullspaceOrthogonality(Scene):
    def construct(self):
        self.camera.background_color = "#101827"

        def heading(s):
            return Text(s, font_size=37).to_edge(UP, buff=0.4)

        def caption(s):
            return Text(s, font_size=26, color=GREY_A).to_edge(DOWN, buff=0.4)

        title = heading("Why is the null space perpendicular to the row space?")
        theorem = MathTex(
            r"\operatorname{Null}(A)=\operatorname{Col}(A^{\mathsf T})^\perp",
            font_size=60
        )
        setup = MathTex(r"A\in\mathbb R^{m\times n},\qquad x\in\mathbb R^n", font_size=35)
        setup.next_to(theorem, DOWN, buff=0.42)
        self.play(Write(title), Write(theorem), FadeIn(setup))
        self.wait(3)

        row_title = heading("What does each component of Ax measure?")
        motivation = caption("Each row takes one dot product with x.")
        self.play(ReplacementTransform(title, row_title), FadeOut(theorem, setup))
        rows = [
            MathTex(r"(Ax)_1", "=", r"r_1\cdot x", r"\quad", r"r_1=A_{1,:}^{\mathsf T}"),
            MathTex(r"(Ax)_2", "=", r"r_2\cdot x", r"\quad", r"r_2=A_{2,:}^{\mathsf T}"),
            MathTex(r"\vdots"),
            MathTex(r"(Ax)_m", "=", r"r_m\cdot x", r"\quad", r"r_m=A_{m,:}^{\mathsf T}"),
        ]
        for row, color in zip(rows, [TEAL_A, BLUE_A, WHITE, GOLD_A]):
            if len(row) > 1:
                row[2].set_color(color)
                row[4].set_color(color)
        row_group = VGroup(*rows).arrange(DOWN, buff=0.27)
        self.play(FadeIn(motivation))
        self.play(LaggedStart(*(Write(row) for row in rows), lag_ratio=0.45))
        self.wait(3)
        zero_test = MathTex(
            r"Ax=0\quad\Longleftrightarrow\quad r_i\cdot x=0\quad(1\le i\le m)",
            font_size=46
        )
        orth_caption = caption("Every output is zero exactly when x is orthogonal to every row.")
        self.play(ReplacementTransform(row_group, zero_test),
                  ReplacementTransform(motivation, orth_caption))
        self.wait(4)

        example_title = heading("3D example: two rows span a plane")
        matrix = MathTex(
            r"A=\begin{bmatrix}1&0&0\\1&1&0\end{bmatrix}",
            font_size=41
        ).move_to(LEFT * 4.25 + UP * 1.65)
        first = MathTex(r"r_1=(1,0,0)^{\mathsf T}", color=TEAL_A, font_size=36)
        second = MathTex(r"r_2=(1,1,0)^{\mathsf T}", color=BLUE_A, font_size=36)
        normal = MathTex(r"x=(0,0,t)^{\mathsf T}", color=YELLOW, font_size=36)
        tests = VGroup(first, second, normal).arrange(DOWN, aligned_edge=LEFT, buff=0.30)
        tests.next_to(matrix, DOWN, buff=0.55)
        self.play(FadeOut(zero_test, orth_caption),
                  ReplacementTransform(row_title, example_title), Write(matrix))
        origin = np.array([2.6, -0.65, 0.0])

        def p(a, b, c=0):
            return origin + np.array([1.50*a - 0.75*b, 0.30*a + 0.64*b + 1.45*c, 0])

        plane = Polygon(p(-1.4, -1.3), p(1.4, -1.3), p(1.4, 1.3),
                        p(-1.4, 1.3), color=BLUE, fill_opacity=0.23, stroke_width=2)
        r1 = Arrow(p(0, 0), p(1, 0), buff=0, color=TEAL_A)
        r2 = Arrow(p(0, 0), p(1, 1), buff=0, color=BLUE_A)
        label1 = MathTex("r_1", color=TEAL_A).next_to(r1.get_end(), RIGHT, buff=0.1)
        label2 = MathTex("r_2", color=BLUE_A).next_to(r2.get_end(), UP, buff=0.06)
        plane_label = MathTex(
            r"\operatorname{Col}(A^{\mathsf T})", color=BLUE_A, font_size=35
        ).next_to(plane, DOWN, buff=0.20)
        self.play(GrowArrow(r1), FadeIn(label1), Write(first))
        self.play(GrowArrow(r2), FadeIn(label2), Write(second))
        self.play(FadeIn(plane), Write(plane_label))
        self.bring_to_front(r1, r2, label1, label2)
        self.wait(3)
        solve = MathTex(
            r"x_1=0,\quad x_1+x_2=0", font_size=33
        ).next_to(tests, DOWN, buff=0.33)
        self.play(Write(solve))
        self.wait(1.5)
        line = DashedLine(p(0, 0, -1.0), p(0, 0, 1.6), color=YELLOW)
        vector = Arrow(p(0, 0), p(0, 0, 1.48), buff=0, color=YELLOW)
        right_mark = VMobject(color=YELLOW, stroke_width=2).set_points_as_corners(
            [p(0.19, 0), p(0.19, 0, 0.19), p(0, 0, 0.19)]
        )
        null_label = MathTex(r"\operatorname{Null}(A)", color=YELLOW, font_size=35)
        null_label.next_to(vector.get_end(), UP, buff=0.10)
        self.play(Create(line), GrowArrow(vector), Create(right_mark),
                  Write(null_label), Write(normal))
        self.wait(4)

        proof_title = heading("General proof: from rows to their span")
        span = MathTex(
            r"y\in\operatorname{Col}(A^{\mathsf T})"
            r"\quad\Longleftrightarrow\quad "
            r"y=\sum_{i=1}^{m}c_i r_i\ \ (c_i\in\mathbb R)",
            font_size=41
        ).shift(UP * 1.55)
        self.play(FadeOut(matrix, tests, solve, r1, r2, label1, label2, plane, plane_label,
                          line, vector, right_mark, null_label),
                  ReplacementTransform(example_title, proof_title))
        self.play(Write(span))
        self.wait(4)
        calculation = MathTex(
            r"x\cdot y", "=", r"x\cdot\left(\sum_i c_i r_i\right)",
            "=", r"\sum_i c_i(x\cdot r_i)", "=", "0", font_size=45
        ).shift(UP * 0.30)
        calculation[4].set_color(TEAL_A)
        forward = caption("If Ax = 0, every term vanishes, so x is orthogonal to the whole span.")
        self.play(FadeIn(forward))
        self.play(Write(calculation[:3]))
        self.play(Write(calculation[3:5]))
        self.play(Write(calculation[5:]))
        self.wait(4)

        reverse = MathTex(
            r"x\perp\operatorname{Col}(A^{\mathsf T})\quad"
            r"\Longrightarrow\quad x\cdot r_i=0\ (\forall i)"
            r"\quad\Longrightarrow\quad Ax=0", font_size=39
        ).shift(DOWN * 0.8)
        backward = caption("Conversely, each row is itself in the row space.")
        self.play(ReplacementTransform(forward, backward), Write(reverse))
        self.wait(4)
        theorem.to_edge(DOWN, buff=0.64).set_color(YELLOW)
        self.play(FadeOut(backward), Write(theorem))
        self.wait(5)
