"""Very small layout helper."""


class Layout:
    __slots__ = ()

    @staticmethod
    def stack_vertical(widgets, x=0, y=0, spacing=0):
        cursor = int(y)
        for widget in widgets:
            widget.x = int(x)
            widget.y = cursor
            cursor += widget.height + int(spacing)
