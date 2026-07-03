"""Touch event object for ugraphics.gui."""


class TouchEvent:
    __slots__ = ("x", "y", "type")

    DOWN = 0
    MOVE = 1
    UP = 2

    def __init__(self, x=0, y=0, event_type=UP):
        self.x = int(x)
        self.y = int(y)
        self.type = int(event_type)

    def set(self, x, y, event_type):
        self.x = int(x)
        self.y = int(y)
        self.type = int(event_type)
        return self

    @property
    def is_down(self):
        return self.type == self.DOWN

    @property
    def is_move(self):
        return self.type == self.MOVE

    @property
    def is_up(self):
        return self.type == self.UP
