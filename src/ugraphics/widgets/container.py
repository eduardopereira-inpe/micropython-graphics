"""Container widget with child management."""

from ugraphics.widgets.widget import Widget


class Container(Widget):
    __slots__ = ("_children",)

    def __init__(self, x=0, y=0, width=0, height=0):
        super().__init__(x=x, y=y, width=width, height=height)
        self._children = []

    @property
    def children(self):
        return self._children

    def add(self, widget):
        self._children.append(widget)

    def remove(self, widget):
        if widget in self._children:
            self._children.remove(widget)

    def update(self, now):
        for child in self._children:
            if getattr(child, "visible", True) and hasattr(child, "update"):
                child.update(now)

    def draw(self, display):
        for child in self._children:
            if getattr(child, "visible", True) and hasattr(child, "draw"):
                child.draw(display)
