"""Minimal widget base kept separate from display drivers."""


class Widget:
    __slots__ = ("x", "y", "width", "height", "visible")

    def __init__(self, x=0, y=0, width=0, height=0):
        self.x = int(x)
        self.y = int(y)
        self.width = int(width)
        self.height = int(height)
        self.visible = True

    def update(self, now):
        pass

    def draw(self, display):
        pass
