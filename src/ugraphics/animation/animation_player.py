"""Animation player adapted from CYDGUI Animator."""

from time import ticks_diff

from ugraphics.animation.animation import AnimationMode


class AnimationPlayer:
    __slots__ = ("_animation", "_frame", "_last_time", "_direction", "_playing", "_finished")

    def __init__(self, animation=None):
        self._animation = None
        self._frame = 0
        self._last_time = None
        self._direction = 1
        self._playing = False
        self._finished = False

        if animation is not None:
            self.play(animation)

    @property
    def animation(self):
        return self._animation

    @property
    def frame_index(self):
        return self._frame

    @property
    def frame(self):
        if self._animation is None:
            return None

        return self._animation.frame(self._frame)

    @property
    def playing(self):
        return self._playing

    @property
    def finished(self):
        return self._finished

    def play(self, animation):
        self._animation = animation
        self.restart()

    def restart(self):
        if self._animation is None:
            return

        self._frame = 0
        self._direction = 1
        self._last_time = None
        self._playing = True
        self._finished = False

    def stop(self):
        self._playing = False

    def update(self, now):
        if not self._playing or self._animation is None:
            return

        if self._last_time is None:
            self._last_time = now
            return

        current_frame = self.frame
        if hasattr(current_frame, "has_custom_duration") and current_frame.has_custom_duration():
            interval = current_frame.duration
        else:
            interval = 1000 // self._animation.fps

        if ticks_diff(now, self._last_time) < interval:
            return

        self._last_time = now
        self._advance()

    def _advance(self):
        mode = self._animation.mode

        if mode == AnimationMode.HOLD:
            return

        if mode == AnimationMode.LOOP:
            self._frame += 1
            if self._frame >= len(self._animation):
                self._frame = 0
            return

        if mode == AnimationMode.ONCE:
            if self._frame < (len(self._animation) - 1):
                self._frame += 1
            else:
                self._finished = True
                self._playing = False
            return

        if mode == AnimationMode.PING_PONG:
            self._frame += self._direction
            if self._frame >= len(self._animation):
                self._frame = len(self._animation) - 2
                self._direction = -1
            elif self._frame < 0:
                self._frame = 1
                self._direction = 1
            return
