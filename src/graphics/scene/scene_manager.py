"""Scene manager helper."""


class SceneManager:
    __slots__ = ("_scenes", "_current")

    def __init__(self):
        self._scenes = {}
        self._current = None

    @property
    def current(self):
        return self._current

    def register(self, scene):
        self._scenes[scene.name] = scene

    def set_current(self, name):
        self._current = self._scenes.get(name)

    def update(self, now):
        if self._current is not None:
            self._current.update(now)

    def draw(self, display):
        if self._current is not None:
            self._current.draw(display)
