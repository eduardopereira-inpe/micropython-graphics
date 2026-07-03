"""Tile map container and draw helper."""


class TileMap:
    __slots__ = ("tileset", "layers", "tile_width", "tile_height")

    def __init__(self, tileset):
        self.tileset = tileset
        self.layers = []
        self.tile_width = tileset.tile_width
        self.tile_height = tileset.tile_height

    def add_layer(self, layer):
        self.layers.append(layer)

    def draw(self, display, camera=None):
        cam_x = int(camera.x) if camera is not None else 0
        cam_y = int(camera.y) if camera is not None else 0

        for layer in self.layers:
            if not layer.visible:
                continue

            for ty in range(layer.height):
                for tx in range(layer.width):
                    tile_index = layer.tile_at(tx, ty)
                    if tile_index == 0:
                        continue

                    tile = self.tileset.tile(tile_index)
                    if tile is None:
                        continue

                    px = tx * self.tile_width - cam_x
                    py = ty * self.tile_height - cam_y

                    display.draw_bitmap(px, py, tile, self.tile_width, self.tile_height)
