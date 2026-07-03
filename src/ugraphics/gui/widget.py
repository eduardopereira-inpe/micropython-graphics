"""GUI widget base with dirty propagation."""

from ugraphics.core.rect import Rect


class Widget:
    __slots__ = ("_rect", "_visible", "_enabled", "_dirty", "_parent")

    def __init__(self, x=0, y=0, width=0, height=0, visible=True, enabled=True):
        self._rect = Rect(x=x, y=y, width=width, height=height)
        self._visible = bool(visible)
        self._enabled = bool(enabled)
        self._dirty = True
        self._parent = None

    @property
    def rect(self):
        return self._rect

    @property
    def x(self):
        return self._rect.x

    @x.setter
    def x(self, value):
        self.move_to(value, self._rect.y)

    @property
    def y(self):
        return self._rect.y

    @y.setter
    def y(self, value):
        self.move_to(self._rect.x, value)

    @property
    def width(self):
        return self._rect.width

    @width.setter
    def width(self, value):
        self.resize(value, self._rect.height)

    @property
    def height(self):
        return self._rect.height

    @height.setter
    def height(self, value):
        self.resize(self._rect.width, value)

    def move_to(self, x, y):
        x = int(x)
        y = int(y)
        if self._rect.x == x and self._rect.y == y:
            return
        self._rect.x = x
        self._rect.y = y
        self.invalidate()

    def resize(self, width, height):
        width = int(width)
        height = int(height)
        if self._rect.width == width and self._rect.height == height:
            return
        self._rect.width = width
        self._rect.height = height
        self.invalidate()

    @property
    def absolute_x(self):
        return self._parent.absolute_x + self.x if self._parent else self.x

    @property
    def absolute_y(self):
        return self._parent.absolute_y + self.y if self._parent else self.y

    def contains(self, x, y):
        ax = self.absolute_x
        ay = self.absolute_y
        x = int(x)
        y = int(y)
        return ax <= x < (ax + self.width) and ay <= y < (ay + self.height)

    @property
    def visible(self):
        return self._visible

    @visible.setter
    def visible(self, value):
        value = bool(value)
        if self._visible == value:
            return
        self._visible = value
        self.invalidate()

    @property
    def enabled(self):
        return self._enabled

    @enabled.setter
    def enabled(self, value):
        value = bool(value)
        if self._enabled == value:
            return
        self._enabled = value
        self.invalidate()

    @property
    def dirty(self):
        return self._dirty

    def invalidate(self):
        self._dirty = True
        if self._parent is not None:
            self._parent.child_invalidated(self)

    def validate(self):
        self._dirty = False

    def draw(self, renderer):
        self.validate()

    def on_touch(self, event):
        return False

    @property
    def parent(self):
        return self._parent

    def on_attach(self, parent):
        self._parent = parent

    def on_detach(self):
        self._parent = None
