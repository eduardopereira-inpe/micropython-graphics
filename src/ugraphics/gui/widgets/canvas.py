"""Canvas widget for custom drawing using ugraphics.gui runtime."""

from ugraphics.gui.widget import Widget


class Canvas(Widget):
    __slots__ = ("bg_color", "on_draw")

    def __init__(self, x=0, y=0, width=100, height=100, bg_color=None, on_draw=None):
        super().__init__(x=x, y=y, width=width, height=height)
        self.bg_color = bg_color
        self.on_draw = on_draw

    def draw(self, display):
        if not self.visible:
            return

        ax = self.absolute_x
        ay = self.absolute_y

        if self.bg_color is not None:
            display.fill_rect(ax, ay, self.width, self.height, int(self.bg_color))

        if self.on_draw is not None:
            self.on_draw(display, self)

        self.validate()
