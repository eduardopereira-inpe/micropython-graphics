"""Scene layer managing ordered drawables."""


class Layer:
    __slots__ = ("_items", "visible")

    def __init__(self):
        self._items = []
        self.visible = True

    @property
    def items(self):
        return self._items

    def add(self, item):
        self._items.append(item)

    def remove(self, item):
        if item in self._items:
            self._items.remove(item)

    def update(self, now):
        if not self.visible:
            return

        for item in self._items:
            if hasattr(item, "update"):
                item.update(now)

    def draw(self, display):
        if not self.visible:
            return

        for item in self._items:
            if getattr(item, "visible", True) and hasattr(item, "draw"):
                item.draw(display)
