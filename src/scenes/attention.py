"""Scaled dot-product self-attention mechanism — full matrix walkthrough with narration."""

import os
from dotenv import load_dotenv
load_dotenv()

from manim import *
from manim_voiceover import VoiceoverScene
from manim_voiceover.services.elevenlabs import ElevenLabsService
import numpy as np

config.background_color = BLACK
config.frame_width = 8
config.frame_height = 8
config.pixel_width = 1080
config.pixel_height = 1080

MAT_SCALE = 0.65
FONT_SM = 20
FONT_MD = 26
FONT_LG = 32
HEADING_BUFF = 0.5


class ScaledDotProductAttention(VoiceoverScene):
    """Walk through scaled dot-product attention with concrete matrices and narration."""

    def setup(self):
        super().setup()
        self.set_speech_service(
            ElevenLabsService(
                voice_name="Daniel",
                model="eleven_multilingual_v2",
                transcription_model=None,
            )
        )

        # Input embeddings (3 tokens x 4 dims)
        self.X = np.array([
            [1, 0, 1, 0],
            [0, 1, 0, 1],
            [1, 1, 0, 0],
        ], dtype=float)

        # Weight matrices (4x2 each)
        self.W_Q = np.array([[1, 0], [0, 1], [1, 0], [0, 1]], dtype=float)
        self.W_K = np.array([[0, 1], [1, 0], [0, 1], [1, 0]], dtype=float)
        self.W_V = np.array([[1, 1], [0, 1], [1, 0], [0, 0]], dtype=float)

        # Derived
        self.Q = self.X @ self.W_Q
        self.K = self.X @ self.W_K
        self.V = self.X @ self.W_V
        self.scores = self.Q @ self.K.T
        self.d_k = 2
        self.scaled = self.scores / np.sqrt(self.d_k)
        exp_s = np.exp(self.scaled - self.scaled.max(axis=1, keepdims=True))
        self.attn_weights = exp_s / exp_s.sum(axis=1, keepdims=True)
        self.output = self.attn_weights @ self.V

    def construct(self):
        self.next_section("Title")
        self._title()

        self.next_section("Input Embeddings")
        self._show_inputs()

        self.next_section("Linear Projections")
        self._show_projections()

        self.next_section("Attention Scores")
        self._show_scores()

        self.next_section("Scale and Softmax")
        self._show_scale_softmax()

        self.next_section("Output")
        self._show_output()

        self.next_section("Outro")
        self._outro()

    # ── Title ──────────────────────────────────────────────

    def _title(self):
        title = Text("Scaled Dot-Product Attention", font_size=42, color=WHITE)
        formula = MathTex(
            r"\text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right) V",
            font_size=34, color=BLUE_B,
        )
        group = VGroup(title, formula).arrange(DOWN, buff=0.6)

        with self.voiceover(
            "This is the scaled dot-product attention mechanism, "
            "the core operation inside every transformer."
        ) as tracker:
            self.play(Write(title), run_time=tracker.duration * 0.4)
            self.play(FadeIn(formula, shift=UP * 0.3), run_time=tracker.duration * 0.3)

        self.wait(0.5)
        self.play(FadeOut(group))

    # ── Input embeddings ───────────────────────────────────

    def _show_inputs(self):
        heading = self._heading("Input embeddings  X")
        subtext = MathTex(
            r"X \in \mathbb{R}^{3 \times 4}", font_size=FONT_MD, color=GRAY_B
        ).next_to(heading, DOWN, buff=0.15)

        x_mat = self._mat(self.X, color=BLUE_C, decimals=0)

        tokens = ["the", "cat", "sat"]
        token_labels = VGroup(*[
            Text(t, font_size=FONT_SM, color=YELLOW_C) for t in tokens
        ])

        content_center = ORIGIN + DOWN * 0.3
        x_mat.move_to(content_center)

        for i, label in enumerate(token_labels):
            label.next_to(x_mat.get_rows()[i], LEFT, buff=0.5)

        dim_label = MathTex(
            r"d_{\text{model}} = 4", font_size=FONT_SM, color=GRAY_C
        ).next_to(x_mat, DOWN, buff=0.4)

        with self.voiceover(
            "We start with three input tokens, each represented as a "
            "four-dimensional embedding vector. "
            "Together they form our input matrix X."
        ) as tracker:
            self.play(Write(heading), FadeIn(subtext), run_time=1)
            self.play(
                LaggedStart(*[FadeIn(t, shift=RIGHT * 0.3) for t in token_labels], lag_ratio=0.15),
                run_time=0.8,
            )
            self.play(FadeIn(x_mat), Write(dim_label), run_time=1)

        self.play(
            FadeOut(heading), FadeOut(subtext), FadeOut(dim_label), FadeOut(token_labels),
            FadeOut(x_mat),
        )

    # ── Linear projections Q, K, V ─────────────────────────

    def _show_projections(self):
        heading = self._heading("Linear projections")
        formulas = VGroup(
            MathTex(r"Q = X W_Q", font_size=FONT_MD, color=RED_C),
            MathTex(r"K = X W_K", font_size=FONT_MD, color=GREEN_C),
            MathTex(r"V = X W_V", font_size=FONT_MD, color=TEAL_C),
        ).arrange(RIGHT, buff=1.0).next_to(heading, DOWN, buff=0.25)

        q_group = self._labeled_matrix("Q", self.Q, RED_C)
        k_group = self._labeled_matrix("K", self.K, GREEN_C)
        v_group = self._labeled_matrix("V", self.V, TEAL_C)

        mat_row = VGroup(q_group, k_group, v_group).arrange(RIGHT, buff=1.2)
        mat_row.next_to(formulas, DOWN, buff=0.6)

        with self.voiceover(
            "We project X through three learned weight matrices to get "
            "queries, keys, and values. "
            "Each projection maps from the model dimension down to the head dimension, "
            "which here is two."
        ) as tracker:
            self.play(Write(heading), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(f, shift=UP * 0.2) for f in formulas], lag_ratio=0.2))
            self.play(
                LaggedStart(*[FadeIn(m, shift=UP * 0.3) for m in mat_row], lag_ratio=0.3),
                run_time=2,
            )

        self.q_mat = q_group[1]
        self.k_mat = k_group[1]
        self.v_mat = v_group[1]

        self.play(
            FadeOut(heading), FadeOut(formulas),
            FadeOut(q_group[0]), FadeOut(k_group[0]), FadeOut(v_group[0]),
        )

        # Only show Q and K for score computation; stash V off-screen for later
        target_row = VGroup(self.q_mat, self.k_mat).copy()
        target_row.arrange(RIGHT, buff=2.5).move_to(ORIGIN)

        self.play(
            self.q_mat.animate.move_to(target_row[0]),
            self.k_mat.animate.move_to(target_row[1]),
            FadeOut(self.v_mat),
        )

    # ── QK^T attention scores ──────────────────────────────

    def _show_scores(self):
        heading = self._heading("Attention scores")
        formula = MathTex(r"S = Q K^\top", font_size=FONT_MD, color=GOLD_C).next_to(heading, DOWN, buff=0.2)

        q_label = MathTex(r"Q", font_size=FONT_SM, color=RED_C).next_to(self.q_mat, UP, buff=0.2)
        kt_label = MathTex(r"K^\top", font_size=FONT_SM, color=GREEN_C).next_to(self.k_mat, UP, buff=0.2)
        times_sign = MathTex(r"\times", font_size=30, color=WHITE).move_to(
            (self.q_mat.get_right() + self.k_mat.get_left()) / 2
        )

        with self.voiceover(
            "Now we compute attention scores by taking the dot product of "
            "queries with the transpose of keys. "
            "Each entry in this score matrix tells us how much one token's query "
            "aligns with another token's key."
        ) as tracker:
            self.play(Write(heading), FadeIn(formula), run_time=1)
            self.play(FadeIn(times_sign), Write(q_label), Write(kt_label), run_time=0.8)

            # Fade out Q and K, show result centered
            scores_mat = self._mat(self.scores, color=GOLD_C, decimals=0)
            scores_label = MathTex(r"S = QK^\top", font_size=FONT_SM, color=GOLD_C)
            scores_group = VGroup(scores_label, scores_mat).arrange(DOWN, buff=0.25)
            scores_group.move_to(ORIGIN + DOWN * 0.5)

            self.play(
                FadeOut(self.q_mat), FadeOut(self.k_mat),
                FadeOut(times_sign), FadeOut(q_label), FadeOut(kt_label),
                FadeIn(scores_group),
                run_time=1,
            )

        self.play(
            FadeOut(heading), FadeOut(formula), FadeOut(scores_label),
            scores_mat.animate.move_to(LEFT * 2.5),
        )
        self.scores_mat = scores_mat

    # ── Scale + Softmax ────────────────────────────────────

    def _show_scale_softmax(self):
        heading = self._heading("Scale and softmax")
        scale_formula = MathTex(
            r"\frac{S}{\sqrt{d_k}} = \frac{S}{\sqrt{2}}",
            font_size=FONT_MD, color=GOLD_C,
        ).next_to(heading, DOWN, buff=0.25)

        # Step 1: Scale — show scores → scaled side by side, centered
        scaled_mat = self._mat(self.scaled, color=GOLD_C, decimals=1)
        arrow1 = Arrow(ORIGIN, RIGHT * 1.2, buff=0, color=GRAY_B, stroke_width=2)
        div_label = MathTex(r"\div \sqrt{2}", font_size=FONT_SM, color=GRAY_C)

        scale_row = VGroup(self.scores_mat, arrow1, scaled_mat).arrange(RIGHT, buff=0.4)
        scale_row.move_to(ORIGIN + UP * 0.3)
        div_label.next_to(arrow1, UP, buff=0.1)

        with self.voiceover(
            "Before applying softmax, we scale the scores by "
            "one over the square root of the key dimension. "
            "This prevents the dot products from growing too large "
            "and pushing softmax into regions with vanishing gradients."
        ) as tracker:
            self.play(Write(heading), FadeIn(scale_formula), run_time=1)
            self.play(
                self.scores_mat.animate.move_to(scale_row[0]),
                GrowArrow(arrow1), Write(div_label),
                run_time=0.8,
            )
            self.play(FadeIn(scaled_mat), run_time=1)

        # Step 2: Softmax — clear scale step, show scaled → attn weights
        attn_mat = self._mat(self.attn_weights, color=YELLOW_C, decimals=2)
        softmax_label = Text("softmax (row-wise)", font_size=FONT_SM, color=YELLOW_C)
        arrow2 = Arrow(ORIGIN, RIGHT * 1.2, buff=0, color=GRAY_B, stroke_width=2)

        softmax_row = VGroup(scaled_mat.copy(), arrow2, attn_mat).arrange(RIGHT, buff=0.4)
        softmax_row.move_to(ORIGIN + UP * 0.3)
        softmax_label.next_to(arrow2, UP, buff=0.1)

        row_note = Text("each row sums to 1", font_size=18, color=GRAY_C).next_to(attn_mat, DOWN, buff=0.3)

        with self.voiceover(
            "Then we apply softmax row-wise, "
            "converting each row into a probability distribution. "
            "Each row now sums to one."
        ) as tracker:
            self.play(
                FadeOut(self.scores_mat), FadeOut(arrow1), FadeOut(div_label),
                scaled_mat.animate.move_to(softmax_row[0]),
                run_time=0.5,
            )
            self.play(GrowArrow(arrow2), Write(softmax_label), run_time=0.8)
            self.play(FadeIn(attn_mat), run_time=1)
            self.play(FadeIn(row_note), run_time=0.5)

        self.play(
            FadeOut(heading), FadeOut(scale_formula),
            FadeOut(scaled_mat), FadeOut(softmax_label), FadeOut(arrow2), FadeOut(row_note),
            attn_mat.animate.move_to(LEFT * 3),
        )
        self.attn_mat = attn_mat

    # ── Final output ───────────────────────────────────────

    def _show_output(self):
        heading = self._heading("Weighted sum over values")
        formula = MathTex(
            r"\text{Output} = \text{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right) V",
            font_size=FONT_MD, color=BLUE_B,
        ).next_to(heading, DOWN, buff=0.25)

        times_sign = MathTex(r"\times", font_size=30, color=WHITE)
        equals = MathTex(r"=", font_size=30, color=WHITE)
        output_mat = self._mat(self.output, color=BLUE_C, decimals=2)

        attn_label = MathTex(r"\alpha", font_size=FONT_SM, color=YELLOW_C)
        v_label = MathTex(r"V", font_size=FONT_SM, color=TEAL_C)
        out_label = Text("Output", font_size=FONT_SM, color=BLUE_C)

        # Recreate V matrix fresh (was faded out earlier)
        v_mat_fresh = self._mat(self.V, color=TEAL_C, decimals=0)

        with self.voiceover(
            "Finally, we multiply the attention weights by the value matrix. "
            "Each row of the output is a weighted combination "
            "of all value vectors, where the weights came from the softmax scores. "
            "This is how each token gathers information from every other token "
            "in proportion to their relevance."
        ) as tracker:
            self.play(Write(heading), FadeIn(formula), run_time=1)

            # Build the full multiplication row: attn × V = output
            times_sign.next_to(self.attn_mat, RIGHT, buff=0.4)
            v_mat_fresh.next_to(times_sign, RIGHT, buff=0.4)
            equals.next_to(v_mat_fresh, RIGHT, buff=0.4)
            output_mat.next_to(equals, RIGHT, buff=0.4)

            self.play(FadeIn(times_sign), FadeIn(v_mat_fresh), run_time=0.8)
            self.play(FadeIn(equals), FadeIn(output_mat, shift=LEFT * 0.3), run_time=1)

            attn_label.next_to(self.attn_mat, UP, buff=0.2)
            v_label.next_to(v_mat_fresh, UP, buff=0.2)
            out_label.next_to(output_mat, UP, buff=0.2)
            self.play(Write(attn_label), Write(v_label), Write(out_label), run_time=0.8)

        self.play(*[FadeOut(m) for m in self.mobjects])

    # ── Outro ──────────────────────────────────────────────

    def _outro(self):
        lines = VGroup(
            MathTex(
                r"\text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right) V",
                font_size=34, color=BLUE_B,
            ),
            Text("Each token's output is a weighted combination", font_size=FONT_MD, color=GRAY_A),
            Text("of all value vectors, weighted by query-key similarity.", font_size=FONT_MD, color=GRAY_A),
        ).arrange(DOWN, buff=0.4)

        with self.voiceover(
            "And that is scaled dot-product attention. "
            "Queries ask questions, keys advertise content, "
            "and the dot product between them determines how much "
            "each value contributes to the output."
        ) as tracker:
            self.play(FadeIn(lines[0]), run_time=1)
            self.play(
                LaggedStart(FadeIn(lines[1], shift=UP * 0.2), FadeIn(lines[2], shift=UP * 0.2), lag_ratio=0.3),
                run_time=1.5,
            )

        self.wait(1)
        self.play(FadeOut(lines))

    # ── Helpers ────────────────────────────────────────────

    def _heading(self, text):
        return Text(text, font_size=FONT_LG, color=GRAY_A).to_edge(UP, buff=HEADING_BUFF)

    def _mat(self, arr, color=WHITE, decimals=None):
        if decimals is not None:
            if decimals == 0:
                entries = [[str(int(v)) for v in row] for row in arr]
            else:
                entries = [[f"{v:.{decimals}f}" for v in row] for row in arr]
        else:
            entries = [[str(v) for v in row] for row in arr]

        mat = Matrix(
            entries,
            element_to_mobject=lambda s: Text(s, font_size=FONT_SM, color=color),
            bracket_config={"color": GRAY_B},
            h_buff=1.0,
            v_buff=0.7,
        )
        return mat.scale(MAT_SCALE)

    def _labeled_matrix(self, label_tex, arr, color):
        label = MathTex(label_tex, font_size=FONT_MD, color=color)
        mat = self._mat(arr, color=color, decimals=0)
        group = VGroup(label, mat).arrange(DOWN, buff=0.25)
        return group
