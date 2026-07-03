"""Full-screen RGB565 image background."""

from ugraphics.backgrounds.background import Background


class ImageBackground(Background):
    __slots__ = ("_buffer", "_width", "_height")

    def __init__(self, buffer, width, height):
        self._buffer = buffer
        self._width = int(width)
        self._height = int(height)

    def draw(self, display):
        display.draw_bitmap(0, 0, self._buffer, self._width, self._height)
