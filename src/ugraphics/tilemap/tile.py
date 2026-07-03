"""Tile record."""


class Tile:
    __slots__ = ("index", "properties")

    def __init__(self, index, properties=None):
        self.index = int(index)
        self.properties = properties if properties is not None else {}
