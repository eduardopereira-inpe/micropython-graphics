"""Solid color background."""

from ugraphics.backgrounds.background import Background


class SolidBackground(Background):
    __slots__ = ("_color",)

    def __init__(self, color=0x0000):
        self._color = int(color)

    @property
    def color(self):
        return self._color

    def draw(self, display):
        display.clear(self._color)
