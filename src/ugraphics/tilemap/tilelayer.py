"""Single tile layer."""


class TileLayer:
    __slots__ = ("width", "height", "data", "visible")

    def __init__(self, width, height, data=None):
        self.width = int(width)
        self.height = int(height)
        self.data = data if data is not None else [0] * (self.width * self.height)
        self.visible = True

    def tile_at(self, x, y):
        if x < 0 or y < 0 or x >= self.width or y >= self.height:
            return 0

        return self.data[y * self.width + x]
