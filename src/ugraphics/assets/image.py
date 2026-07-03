"""Raw image asset container."""


class ImageAsset:
    __slots__ = ("buffer", "width", "height")

    def __init__(self, buffer, width, height):
        self.buffer = buffer
        self.width = int(width)
        self.height = int(height)
