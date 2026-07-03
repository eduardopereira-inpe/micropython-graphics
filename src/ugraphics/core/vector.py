"""Minimal 2D vector for engine state."""


class Vector2:
    __slots__ = ("x", "y")

    def __init__(self, x=0, y=0):
        self.x = float(x)
        self.y = float(y)

    def set(self, x, y):
        self.x = float(x)
        self.y = float(y)

    def add(self, other):
        self.x += other.x
        self.y += other.y
