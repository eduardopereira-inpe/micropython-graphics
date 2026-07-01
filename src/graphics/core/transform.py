"""Simple transform state for drawables."""


class Transform2D:
    __slots__ = ("x", "y", "flip_x", "flip_y")

    def __init__(self, x=0, y=0, flip_x=False, flip_y=False):
        self.x = int(x)
        self.y = int(y)
        self.flip_x = bool(flip_x)
        self.flip_y = bool(flip_y)

    def set_position(self, x, y):
        self.x = int(x)
        self.y = int(y)

    def set_flip(self, flip_x=False, flip_y=False):
        self.flip_x = bool(flip_x)
        self.flip_y = bool(flip_y)
