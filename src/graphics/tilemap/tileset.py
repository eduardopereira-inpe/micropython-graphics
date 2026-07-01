"""Tileset wrapping atlas-like tile buffers."""


class Tileset:
    __slots__ = ("tile_width", "tile_height", "_tiles")

    def __init__(self, tile_width, tile_height):
        self.tile_width = int(tile_width)
        self.tile_height = int(tile_height)
        self._tiles = {}

    def add_tile(self, index, buffer):
        self._tiles[int(index)] = buffer

    def tile(self, index):
        return self._tiles.get(int(index))
