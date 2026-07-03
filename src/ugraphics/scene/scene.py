"""Scene with background and ordered layers."""

from ugraphics.scene.layer import Layer


class Scene:
    __slots__ = ("name", "background", "layers")

    def __init__(self, name="", background=None):
        self.name = name
        self.background = background
        self.layers = []

    def add_layer(self, layer=None):
        if layer is None:
            layer = Layer()

        self.layers.append(layer)
        return layer

    def update(self, now):
        for layer in self.layers:
            layer.update(now)

    def draw(self, display):
        if self.background is not None:
            self.background.draw(display)

        for layer in self.layers:
            layer.draw(display)
