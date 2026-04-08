"""Meta-Harness paper explainer — X thread clips (1:1).

Audio is generated separately via ElevenLabs SDK and mixed in post with ffmpeg.
Render these as silent video, then combine with narration + BGM.
"""

from manim import *

config.background_color = BLACK
config.frame_width = 8
config.frame_height = 8
config.pixel_width = 1080
config.pixel_height = 1080

FONT_SM = 18
FONT_MD = 24
FONT_LG = 32
FONT_XL = 40

# Audio durations from pre-generated narration (src/audio/)
# Render video slightly longer than audio — ffmpeg -shortest trims to match
CLIP1_DURATION = 48.6 + 3  # clip1_narration.mp3 + buffer
CLIP2_DURATION = 49.5 + 3  # clip2_narration.mp3 + buffer


class Clip1_WhatIsAHarness(Scene):
    """What is a harness and why does it matter?"""

    def construct(self):
        # Split total duration across 4 sections proportionally
        # Narration sections by word count: ~36, ~28, ~32, ~22 words
        d = CLIP1_DURATION
        t1, t2, t3, t4 = d * 0.30, d * 0.24, d * 0.27, d * 0.19

        self.next_section("SameModel")
        self._same_model_different_results(t1)

        self.next_section("WhatIsHarness")
        self._what_is_harness(t2)

        self.next_section("ManualLoop")
        self._manual_loop(t3)

        self.next_section("MetaHarness")
        self._meta_harness_intro(t4)

    def _same_model_different_results(self, dur):
        llm = RoundedRectangle(
            width=2, height=1, corner_radius=0.1,
            color=BLUE_C, fill_opacity=0.2, stroke_width=2,
        )
        llm_text = Text("Same LLM", font_size=FONT_MD, color=BLUE_C)
        llm_text.move_to(llm)
        llm_group = VGroup(llm, llm_text).move_to(UP * 2)

        scores = ["18%", "32%", "55%", "71%", "94%"]
        score_colors = [RED_C, RED_C, YELLOW_C, GREEN_C, GREEN_C]
        score_groups = VGroup()
        for s, c in zip(scores, score_colors):
            box = RoundedRectangle(
                width=1.1, height=0.7, corner_radius=0.08,
                color=c, fill_opacity=0.15, stroke_width=1.5,
            )
            txt = Text(s, font_size=FONT_SM, color=c)
            txt.move_to(box)
            score_groups.add(VGroup(box, txt))

        score_groups.arrange(RIGHT, buff=0.2)
        score_groups.next_to(llm_group, DOWN, buff=1.0)

        gap_text = Text("6× performance gap", font_size=FONT_MD, color=WHITE)
        gap_sub = Text("same model, different harness", font_size=FONT_SM, color=GRAY_B)
        gap = VGroup(gap_text, gap_sub).arrange(DOWN, buff=0.15)
        gap.next_to(score_groups, DOWN, buff=0.8)

        self.play(FadeIn(llm_group), run_time=1)
        self.play(
            LaggedStart(*[FadeIn(sg, shift=UP * 0.2) for sg in score_groups], lag_ratio=0.1),
            run_time=1.5,
        )
        self.play(FadeIn(gap), run_time=1)
        self.wait(dur - 4.5)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)

    def _what_is_harness(self, dur):
        llm_box = RoundedRectangle(
            width=2.2, height=1, corner_radius=0.1,
            color=BLUE_C, fill_opacity=0.2, stroke_width=2,
        )
        llm_label = Text("LLM", font_size=FONT_MD, color=BLUE_C)
        llm_label.move_to(llm_box)
        llm = VGroup(llm_box, llm_label)

        harness_box = RoundedRectangle(
            width=6, height=4.5, corner_radius=0.15,
            color=YELLOW_C, fill_opacity=0.06, stroke_width=2,
        )

        components = [
            ("prompting", UP * 1.5),
            ("retrieval", LEFT * 2.2),
            ("memory", RIGHT * 2.2),
            ("control flow", DOWN * 1.5),
        ]
        comp_mobjects = VGroup()
        for name, offset in components:
            t = Text(name, font_size=FONT_SM, color=GRAY_A)
            t.move_to(offset)
            comp_mobjects.add(t)

        harness_label = Text("harness", font_size=FONT_SM, color=YELLOW_C)
        harness_label.next_to(harness_box, UP, buff=0.15)

        everything = VGroup(harness_box, harness_label, llm, comp_mobjects)
        everything.move_to(ORIGIN)

        self.play(FadeIn(llm), run_time=0.8)
        self.play(Create(harness_box), Write(harness_label), run_time=1)
        self.play(
            LaggedStart(*[FadeIn(c, shift=ORIGIN - c.get_center()) for c in comp_mobjects], lag_ratio=0.15),
            run_time=1.5,
        )
        self.wait(dur - 4.1)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)

    def _manual_loop(self, dur):
        steps = [
            ("run the agent", GRAY_A),
            ("watch it fail", RED_C),
            ("inspect the logs", GRAY_A),
            ("tweak the prompt", GRAY_A),
            ("adjust retrieval", GRAY_A),
            ("try again", GRAY_A),
        ]

        step_mobjects = VGroup()
        for text, color in steps:
            t = Text(text, font_size=FONT_MD, color=color)
            step_mobjects.add(t)

        step_mobjects.arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        step_mobjects.move_to(ORIGIN + LEFT * 0.5)

        self.play(
            LaggedStart(*[FadeIn(s, shift=RIGHT * 0.3) for s in step_mobjects], lag_ratio=0.12),
            run_time=3,
        )
        self.wait(dur - 3.8)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)

    def _meta_harness_intro(self, dur):
        title = Text("Meta-Harness", font_size=FONT_XL, color=WHITE, weight=BOLD)
        desc = Text(
            "automate the harness, not the model",
            font_size=FONT_MD, color=GRAY_A,
        )
        group = VGroup(title, desc).arrange(DOWN, buff=0.4)

        self.play(FadeIn(title, scale=0.9), run_time=1)
        self.play(FadeIn(desc, shift=UP * 0.2), run_time=0.8)
        self.wait(dur - 2.6)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)


class Clip2_TheLoop(Scene):
    """How Meta-Harness works: the optimization loop."""

    def construct(self):
        d = CLIP2_DURATION
        t1, t2, t3, t4 = d * 0.18, d * 0.52, d * 0.12, d * 0.18

        self.next_section("Setup")
        self._the_setup(t1)

        self.next_section("Loop")
        self._the_loop(t2)

        self.next_section("Scale")
        self._scale(t3)

        self.next_section("Punchline")
        self._punchline(t4)

    def _the_setup(self, dur):
        file_box = RoundedRectangle(
            width=6, height=4.2, corner_radius=0.1,
            color=YELLOW_C, fill_opacity=0.08, stroke_width=2,
        )
        file_label = Text("harness.py", font_size=FONT_SM, color=YELLOW_C)
        file_label.next_to(file_box, UP, buff=0.15)

        code_text = Text(
            "def construct_prompt(task):\n"
            "    examples = retrieve(task)\n"
            "    return format(examples)\n"
            "\n"
            "def run(model, task):\n"
            "    prompt = construct_prompt(task)\n"
            "    return model(prompt)",
            font_size=13, color=GRAY_A, font="Monospace",
            line_spacing=1.4,
        )
        code_text.move_to(file_box)

        file_group = VGroup(file_box, file_label, code_text)
        file_group.move_to(ORIGIN + UP * 0.5)

        agent_label = Text("coding agent optimizes this end to end", font_size=FONT_SM, color=BLUE_C)
        agent_label.next_to(file_group, DOWN, buff=0.6)

        self.play(Create(file_box), Write(file_label), run_time=0.8)
        self.play(FadeIn(code_text), run_time=1)
        self.play(FadeIn(agent_label, shift=UP * 0.2), run_time=0.8)
        self.wait(dur - 3.4)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)

    def _the_loop(self, dur):
        def make_node(label, sublabel, color):
            box = RoundedRectangle(
                width=2.4, height=1.4, corner_radius=0.1,
                color=color, fill_opacity=0.12, stroke_width=2,
            )
            l1 = Text(label, font_size=FONT_SM, color=color)
            l2 = Text(sublabel, font_size=14, color=GRAY_C)
            content = VGroup(l1, l2).arrange(DOWN, buff=0.1)
            content.move_to(box)
            return VGroup(box, content)

        filesystem = make_node("Filesystem", "code + scores + traces", TEAL_C)
        proposer = make_node("Proposer", "reads history", BLUE_C)
        harness = make_node("New Harness", "proposed code", YELLOW_C)
        evaluate = make_node("Evaluate", "run on tasks", GREEN_C)

        filesystem.move_to(UP * 1.8 + LEFT * 2)
        proposer.move_to(UP * 1.8 + RIGHT * 2)
        harness.move_to(DOWN * 1 + RIGHT * 2)
        evaluate.move_to(DOWN * 1 + LEFT * 2)

        nodes = VGroup(filesystem, proposer, harness, evaluate)

        a1 = Arrow(filesystem.get_right(), proposer.get_left(), buff=0.15, color=GRAY_B, stroke_width=2)
        a2 = Arrow(proposer.get_bottom(), harness.get_top(), buff=0.15, color=GRAY_B, stroke_width=2)
        a3 = Arrow(harness.get_left(), evaluate.get_right(), buff=0.15, color=GRAY_B, stroke_width=2)
        a4 = Arrow(evaluate.get_top(), filesystem.get_bottom(), buff=0.15, color=GRAY_B, stroke_width=2)

        arrows = VGroup(a1, a2, a3, a4)
        self.loop_group = VGroup(nodes, arrows).move_to(ORIGIN + UP * 0.3)

        self.play(FadeIn(filesystem), run_time=0.8)
        self.play(GrowArrow(a1), FadeIn(proposer), run_time=0.8)
        self.play(GrowArrow(a2), FadeIn(harness), run_time=0.8)
        self.play(GrowArrow(a3), FadeIn(evaluate), run_time=0.8)
        self.play(GrowArrow(a4), run_time=0.5)
        self.wait(dur - 4.5)

    def _scale(self, dur):
        self.play(self.loop_group.animate.scale(0.65).to_edge(UP, buff=0.5), run_time=0.8)

        stats = VGroup(
            Text("~20 iterations", font_size=FONT_MD, color=WHITE),
            Text("~60 harnesses explored", font_size=FONT_MD, color=WHITE),
        ).arrange(DOWN, buff=0.25)
        stats.next_to(self.loop_group, DOWN, buff=0.6)

        self.play(
            LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in stats], lag_ratio=0.3),
            run_time=1.5,
        )
        self.wait(dur - 2.3)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)

    def _punchline(self, dur):
        line1 = Text("The search space is not", font_size=FONT_MD, color=GRAY_A)
        line2 = Text("model weights.", font_size=FONT_LG, color=RED_C, weight=BOLD)
        line3 = Text("It is the program", font_size=FONT_MD, color=GRAY_A)
        line4 = Text("controlling the model.", font_size=FONT_LG, color=GREEN_C, weight=BOLD)

        group = VGroup(line1, line2, line3, line4).arrange(DOWN, buff=0.25)
        group.move_to(ORIGIN)

        self.play(FadeIn(line1), FadeIn(line2), run_time=1)
        self.play(FadeIn(line3), FadeIn(line4), run_time=1)
        self.wait(dur - 2.8)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
