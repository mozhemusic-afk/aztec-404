"""Manim demo. Çalıştır:
.venv/bin/manim -ql manim-2d/demo.py Intro --media_dir renders/manim
"""
from manim import *


class Intro(Scene):
    def construct(self):
        circle = Circle(color=ORANGE, fill_opacity=0.6)
        square = Square(color=BLUE, fill_opacity=0.6)
        self.play(Create(circle))
        self.play(Transform(circle, square))
        self.play(circle.animate.rotate(PI / 2).scale(1.5))
        self.play(FadeOut(circle))
