"""Animation frame metadata."""


class Frame:
    __slots__ = ("_index", "_duration", "_anchor_x", "_anchor_y", "_data")

    def __init__(self, index, duration=None, anchor_x=0, anchor_y=0, data=None):
        self._index = int(index)
        self._duration = duration
        self._anchor_x = int(anchor_x)
        self._anchor_y = int(anchor_y)
        self._data = data

    @property
    def index(self):
        return self._index

    @property
    def duration(self):
        return self._duration

    @property
    def anchor_x(self):
        return self._anchor_x

    @property
    def anchor_y(self):
        return self._anchor_y

    @property
    def data(self):
        return self._data

    def has_custom_duration(self):
        return self._duration is not None
