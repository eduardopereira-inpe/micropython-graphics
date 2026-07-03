"""Sprite sheet loader with optional frame cache."""


class SpriteFrame:
    __slots__ = ("_index", "_buffer", "_width", "_height")

    def __init__(self, index, buffer, width, height):
        self._index = index
        self._buffer = buffer
        self._width = width
        self._height = height

    @property
    def index(self):
        return self._index

    @property
    def buffer(self):
        return self._buffer

    @property
    def width(self):
        return self._width

    @property
    def height(self):
        return self._height


class SpriteSheet:
    __slots__ = (
        "_path",
        "_frame_width",
        "_frame_height",
        "_sheet_width",
        "_sheet_height",
        "_columns",
        "_rows",
        "_frame_size",
        "_cache",
        "_cache_order",
        "_cache_size",
        "_file",
        "_closed",
    )

    def __init__(self, path, frame_width, frame_height, sheet_width, sheet_height, cache_size=8):
        self._path = path
        self._frame_width = int(frame_width)
        self._frame_height = int(frame_height)
        self._sheet_width = int(sheet_width)
        self._sheet_height = int(sheet_height)
        self._columns = self._sheet_width // self._frame_width
        self._rows = self._sheet_height // self._frame_height
        self._frame_size = self._frame_width * self._frame_height * 2
        self._cache = {}
        self._cache_order = []
        self._cache_size = int(cache_size)
        self._file = open(path, "rb")
        self._closed = False

    @property
    def frame_width(self):
        return self._frame_width

    @property
    def frame_height(self):
        return self._frame_height

    @property
    def columns(self):
        return self._columns

    @property
    def rows(self):
        return self._rows

    @property
    def frame_count(self):
        return self._columns * self._rows

    def row(self, row, start=0, count=None):
        if count is None:
            count = self._columns - start

        first = row * self._columns + start
        return range(first, first + count)

    def get_frame(self, index, flip_x=False, flip_y=False):
        key = (index, flip_x, flip_y)
        if self._cache_size != 0:
            frame = self._cache.get(key)
            if frame is not None:
                return frame

        frame = self._load_frame(index)
        if flip_x or flip_y:
            frame = self._transform(frame, flip_x, flip_y)

        self._add_cache(key, frame)
        return frame

    def clear_cache(self):
        self._cache.clear()
        self._cache_order.clear()

    def close(self):
        if self._closed:
            return

        self.clear_cache()
        self._file.close()
        self._closed = True

    def _add_cache(self, key, frame):
        if self._cache_size == 0 or key in self._cache:
            return

        while len(self._cache_order) >= self._cache_size:
            old = self._cache_order.pop(0)
            del self._cache[old]

        self._cache[key] = frame
        self._cache_order.append(key)

    def _load_frame(self, index):
        if not 0 <= index < self.frame_count:
            raise IndexError("Frame index out of range.")

        column = index % self._columns
        row = index // self._columns

        x = column * self._frame_width
        y = row * self._frame_height

        buffer = bytearray(self._frame_size)
        position = 0

        for line in range(self._frame_height):
            offset = ((y + line) * self._sheet_width + x) * 2
            self._file.seek(offset)
            size = self._frame_width * 2
            buffer[position:position + size] = self._file.read(size)
            position += size

        return SpriteFrame(index=index, buffer=buffer, width=self._frame_width, height=self._frame_height)

    def _transform(self, frame, flip_x=False, flip_y=False):
        if not (flip_x or flip_y):
            return frame

        return SpriteFrame(
            index=frame.index,
            buffer=self._flip(frame.buffer, flip_x=flip_x, flip_y=flip_y),
            width=frame.width,
            height=frame.height,
        )

    def _flip(self, source, flip_x=False, flip_y=False):
        w = self._frame_width
        h = self._frame_height
        stride = w * 2
        dst = bytearray(len(source))

        for y in range(h):
            src_row = y * stride
            dst_row = (h - 1 - y) * stride if flip_y else src_row

            for x in range(w):
                src = src_row + x * 2
                dst_col = (w - 1 - x) * 2 if flip_x else x * 2
                dst_index = dst_row + dst_col
                dst[dst_index] = source[src]
                dst[dst_index + 1] = source[src + 1]

        return dst

    def __del__(self):
        try:
            self.close()
        except Exception:
            pass
