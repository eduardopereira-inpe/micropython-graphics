"""Container widget with child tree and dirty-children optimization."""

from ugraphics.gui.widget import Widget


class Container(Widget):
    __slots__ = ("_children", "_dirty_children")

    def __init__(self, x=0, y=0, width=0, height=0, visible=True, enabled=True):
        super().__init__(x=x, y=y, width=width, height=height, visible=visible, enabled=enabled)
        self._children = []
        self._dirty_children = {}

    @property
    def children(self):
        return self._children

    def add(self, widget):
        if widget is None:
            return
        self._children.append(widget)
        widget.on_attach(self)
        self.child_invalidated(widget)

    def remove(self, widget):
        if widget not in self._children:
            return
        self._children.remove(widget)
        self._dirty_children.pop(id(widget), None)
        widget.on_detach()
        self.invalidate()

    def clear(self):
        for child in self._children:
            child.on_detach()
        self._children = []
        self._dirty_children = {}
        self.invalidate()

    def child_invalidated(self, child):
        self._dirty_children[id(child)] = child
        self._dirty = True
        if self.parent is not None:
            self.parent.child_invalidated(self)

    def draw(self, renderer):
        if not self.visible:
            return

        if self._dirty:
            for child in self._children:
                if getattr(child, "visible", True):
                    child.draw(renderer)
            self.validate()
            self._dirty_children.clear()
            return

        if self._dirty_children:
            dirty = tuple(self._dirty_children.values())
            self._dirty_children.clear()
            for child in dirty:
                if getattr(child, "visible", True):
                    child.draw(renderer)

    def validate(self):
        self._dirty = False

    def on_touch(self, event):
        # Top-most child first.
        for child in reversed(self._children):
            if not getattr(child, "visible", True):
                continue
            if child.contains(event.x, event.y) and child.on_touch(event):
                return True
        return False
