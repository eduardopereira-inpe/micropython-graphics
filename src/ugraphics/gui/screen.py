"""Root screen with partial redraw support."""

from ugraphics.gui.container import Container


class Screen(Container):
    __slots__ = ("name", "background", "_needs_full_clear")

    def __init__(self, name="", background=0x0000, width=240, height=320):
        super().__init__(x=0, y=0, width=width, height=height)
        self.name = name
        self.background = int(background)
        self._needs_full_clear = True

    @property
    def dirty(self):
        return self._dirty or len(self._dirty_children) > 0

    def invalidate(self):
        self._dirty = True
        self._needs_full_clear = True

    def child_invalidated(self, child):
        self._dirty_children[id(child)] = child

    def draw(self, renderer):
        if not self.visible:
            return

        if self._needs_full_clear:
            renderer.clear(self.background)
            self._needs_full_clear = False
            self._dirty = True

        super().draw(renderer)

    def dispatch_touch(self, event):
        return self.on_touch(event)

    def on_enter(self):
        self.invalidate()

    def on_leave(self):
        pass
