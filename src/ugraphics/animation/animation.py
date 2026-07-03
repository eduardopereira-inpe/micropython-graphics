"""Animation definition from frame indices."""


class AnimationMode:
    HOLD = 0
    LOOP = 1
    ONCE = 2
    PING_PONG = 3
    RANDOM = 4
    TRIGGER = 5


class Animation:
    __slots__ = ("_name", "_frames", "_fps", "_mode")

    def __init__(self, name, frames, fps=8, mode=AnimationMode.LOOP):
        self._name = name
        self._frames = [int(f) for f in frames]
        self._fps = max(1, int(fps))
        self._mode = mode

    @property
    def name(self):
        return self._name

    @property
    def fps(self):
        return self._fps

    @property
    def mode(self):
        return self._mode

    def frame(self, index):
        return self._frames[index]

    def __len__(self):
        return len(self._frames)

    @classmethod
    def range(cls, name, first, last, fps=8, mode=AnimationMode.LOOP):
        return cls(name=name, frames=range(first, last + 1), fps=fps, mode=mode)

    @classmethod
    def row(cls, sheet, name, row, start=0, count=None, fps=8, mode=AnimationMode.LOOP):
        frames = sheet.row(row=row, start=start, count=count)
        return cls(name=name, frames=frames, fps=fps, mode=mode)
