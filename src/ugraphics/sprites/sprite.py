"""Sprite state + animation + frame resolution."""

from ugraphics.animation.animation_player import AnimationPlayer


class Sprite:
    __slots__ = (
        "_sheet",
        "_atlas",
        "_player",
        "_frame",
        "_x",
        "_y",
        "_vx",
        "_vy",
        "_dx",
        "_dy",
        "_enabled",
        "_opaque",
        "_flip_x",
        "_flip_y",
    )

    def __init__(self, sheet, atlas, x=0, y=0, opaque=True):
        self._sheet = sheet
        self._atlas = atlas
        self._player = AnimationPlayer()
        self._frame = None
        self._x = int(x)
        self._y = int(y)
        self._vx = 0.0
        self._vy = 0.0
        self._dx = 1.0
        self._dy = 1.0
        self._enabled = True
        self._opaque = bool(opaque)
        self._flip_x = False
        self._flip_y = False

    @property
    def sheet(self):
        return self._sheet

    @property
    def atlas(self):
        return self._atlas

    @property
    def x(self):
        return int(self._x)

    @x.setter
    def x(self, value):
        self._x = int(value)

    @property
    def y(self):
        return int(self._y)

    @y.setter
    def y(self, value):
        self._y = int(value)

    @property
    def vx(self):
        return self._vx

    @property
    def vy(self):
        return self._vy

    @property
    def frame(self):
        return self._frame

    @property
    def enabled(self):
        return self._enabled

    @enabled.setter
    def enabled(self, value):
        self._enabled = bool(value)

    @property
    def opaque(self):
        return self._opaque

    @opaque.setter
    def opaque(self, value):
        self._opaque = bool(value)

    def set_velocity(self, vx=0.0, vy=0.0):
        self._vx = float(vx)
        self._vy = float(vy)

    def stop_motion(self):
        self._vx = 0.0
        self._vy = 0.0

    def reverse_x(self):
        self._vx = -self._vx

    def reverse_y(self):
        self._vy = -self._vy

    def move_to(self, x, y):
        self._x = int(x)
        self._y = int(y)

    def move_by(self, dx, dy):
        self._x += int(dx)
        self._y += int(dy)

    def set_flip(self, horizontal=False, vertical=False):
        horizontal = bool(horizontal)
        vertical = bool(vertical)

        if horizontal == self._flip_x and vertical == self._flip_y:
            return

        self._flip_x = horizontal
        self._flip_y = vertical
        self._update_frame()

    def play(self, name):
        animation = self._atlas.animation(name)
        if animation is None:
            raise ValueError("Unknown animation '{}'".format(name))

        self._player.play(animation)
        self._update_frame()

    def stop(self):
        self._player.stop()

    def restart(self):
        self._player.restart()
        self._update_frame()

    def update(self, now):
        self._player.update(now)
        self._update_frame()

    def _update_frame(self):
        self._x += self._vx * self._dx
        self._y += self._vy * self._dy

        animation = self._player.animation
        if animation is None:
            self._frame = None
            return

        frame = self._player.frame
        if frame is None:
            self._frame = None
            return

        self._frame = self._sheet.get_frame(frame, flip_x=self._flip_x, flip_y=self._flip_y)
