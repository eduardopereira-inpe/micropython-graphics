"""Base drawable interface for scene objects."""


class Drawable:
    __slots__ = ("visible",)

    def __init__(self):
        self.visible = True

    def update(self, now):
        """Update state with ticks_ms-like timestamp."""

    def draw(self, display):
        """Draw using a display-compatible abstraction."""
