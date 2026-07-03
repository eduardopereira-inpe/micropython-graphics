"""2D camera used to offset world rendering."""


class Camera:
    __slots__ = ("x", "y", "width", "height")

    def __init__(self, x=0, y=0, width=0, height=0):
        self.x = int(x)
        self.y = int(y)
        self.width = int(width)
        self.height = int(height)

    def move_to(self, x, y):
        self.x = int(x)
        self.y = int(y)

    def move_by(self, dx, dy):
        self.x += int(dx)
        self.y += int(dy)
