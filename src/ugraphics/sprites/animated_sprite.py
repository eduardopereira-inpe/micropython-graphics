"""Convenience sprite wrapper exposing explicit animation player semantics."""

from ugraphics.sprites.sprite import Sprite


class AnimatedSprite(Sprite):
    """Compatibility wrapper around Sprite for explicit naming in public API."""

    __slots__ = ()
