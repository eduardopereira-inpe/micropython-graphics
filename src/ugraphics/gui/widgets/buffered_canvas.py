"""Buffered canvas widget for block rendering and explicit flush."""

try:
    from framebuf import FrameBuffer, RGB565
except Exception:
    FrameBuffer = None
    RGB565 = None

from ugraphics.gui.widget import Widget


class _BufferedSurface:
    __slots__ = ("_fbuf",)

    def __init__(self, fbuf):
        self._fbuf = fbuf

    def fill_rect(self, x, y, w, h, color):
        self._fbuf.fill_rect(int(x), int(y), int(w), int(h), int(color))

    def draw_rect(self, x, y, w, h, color):
        x = int(x)
        y = int(y)
        w = int(w)
        h = int(h)
        if w <= 0 or h <= 0:
            return
        self._fbuf.rect(x, y, w, h, int(color))

    def draw_line(self, x0, y0, x1, y1, color):
        self._fbuf.line(int(x0), int(y0), int(x1), int(y1), int(color))

    def draw_text(self, x, y, text, color, bg=0x0000):
        x = int(x)
        y = int(y)
        text = str(text)
        color = int(color)
        bg = int(bg) if bg is not None else None
        if bg is not None:
            self._fbuf.fill_rect(x, y, len(text) * 8, 8, bg)
        self._fbuf.text(text, x, y, color)


class BufferedCanvas(Widget):
    __slots__ = ("bg_color", "on_draw", "_buf", "_surface", "_buffered")

    def __init__(self, x=0, y=0, width=100, height=100, bg_color=0x0000, on_draw=None):
        super().__init__(x=x, y=y, width=width, height=height)
        self.bg_color = int(bg_color)
        self.on_draw = on_draw
        self._buf = None
        self._surface = None
        self._buffered = FrameBuffer is not None and RGB565 is not None

    @property
    def buffered(self):
        return self._buffered

    def _ensure_buffer(self):
        if not self._buffered:
            return False

        size = int(self.width) * int(self.height) * 2
        if size <= 0:
            return False

        if self._buf is None or len(self._buf) != size:
            self._buf = bytearray(size)
            fbuf = FrameBuffer(self._buf, int(self.width), int(self.height), RGB565)
            self._surface = _BufferedSurface(fbuf)

        return True

    def clear(self):
        if self._ensure_buffer():
            self._surface.fill_rect(0, 0, self.width, self.height, self.bg_color)
        self.invalidate()

    def redraw(self):
        if self._ensure_buffer() and self.on_draw is not None:
            self._surface.fill_rect(0, 0, self.width, self.height, self.bg_color)
            self.on_draw(self._surface, self)
        self.invalidate()

    def draw(self, display):
        if not self.visible:
            return

        ax = self.absolute_x
        ay = self.absolute_y

        if self._ensure_buffer():
            if self.dirty:
                self._surface.fill_rect(0, 0, self.width, self.height, self.bg_color)
                if self.on_draw is not None:
                    self.on_draw(self._surface, self)
            display.draw_bitmap(ax, ay, self._buf, self.width, self.height)
            self.validate()
            return

        display.fill_rect(ax, ay, self.width, self.height, self.bg_color)
        if self.on_draw is not None:
            self.on_draw(display, self)
        self.validate()
