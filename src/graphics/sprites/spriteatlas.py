"""Registry of named animations."""


class SpriteAtlas:
    __slots__ = ("_animations",)

    def __init__(self):
        self._animations = {}

    def __len__(self):
        return len(self._animations)

    def add(self, animation):
        name = animation.name
        if name in self._animations:
            raise ValueError("Animation '{}' already exists.".format(name))

        self._animations[name] = animation

    def animation(self, name):
        return self._animations.get(name)

    def remove(self, name):
        if name in self._animations:
            del self._animations[name]

    def clear(self):
        self._animations.clear()

    def names(self):
        return list(self._animations.keys())
