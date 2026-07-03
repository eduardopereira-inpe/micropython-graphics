"""Text label widget for ugraphics.gui."""

from ugraphics.gui.widget import Widget


class Label(Widget):
    __slots__ = ("_text", "color", "bg")

    def __init__(self, text="", x=0, y=0, width=0, height=8, color=0xFFFF, bg=None):
        super().__init__(x=x, y=y, width=width, height=height)
        self._text = str(text)
        self.color = int(color)
        self.bg = bg

    @property
    def text(self):
        return self._text

    @text.setter
    def text(self, value):
        value = str(value)
        if value == self._text:
            return
        self._text = value
        self.invalidate()

    def draw(self, display):
        if not self.visible:
            return

        ax = self.absolute_x
        ay = self.absolute_y
        text = self._text
        bg = self.bg

        w = self.width if self.width > 0 else max(1, len(text) * 8)
        h = self.height if self.height > 0 else 8

        if bg is not None:
            display.fill_rect(ax, ay, w, h, int(bg))

        display.draw_text(ax, ay, text, self.color, bg)
        self.validate()
