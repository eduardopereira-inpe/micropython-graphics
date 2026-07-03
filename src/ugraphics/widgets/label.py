"""Minimal text label widget."""

from ugraphics.widgets.widget import Widget


class Label(Widget):
    __slots__ = ("text", "color", "bg")

    def __init__(self, text="", x=0, y=0, color=0xFFFF, bg=None):
        super().__init__(x=x, y=y, width=0, height=8)
        self.text = str(text)
        self.color = int(color)
        self.bg = bg

    def draw(self, display):
        if not self.visible:
            return

        bg = self.bg
        if bg is not None:
            display.fill_rect(self.x, self.y, max(1, len(self.text) * 8), 8, int(bg))

        display.draw_text(self.x, self.y, self.text, self.color, bg)
