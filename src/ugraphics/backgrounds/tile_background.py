"""Repeated tile background rendering."""

from ugraphics.backgrounds.background import Background


class TileBackground(Background):
    __slots__ = ("_tile", "_tile_width", "_tile_height")

    def __init__(self, tile, tile_width, tile_height):
        self._tile = tile
        self._tile_width = int(tile_width)
        self._tile_height = int(tile_height)

    def draw(self, display):
        y = 0
        while y < display.height:
            x = 0
            while x < display.width:
                display.draw_bitmap(x, y, self._tile, self._tile_width, self._tile_height)
                x += self._tile_width
            y += self._tile_height
