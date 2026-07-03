"""Touch event dispatcher for ugraphics.gui."""

from ugraphics.gui.touch_event import TouchEvent


class EventDispatcher:
    __slots__ = ("_touch", "_pressed", "_last_x", "_last_y", "_event")

    def __init__(self, touch_device=None):
        self._touch = touch_device
        self._pressed = False
        self._last_x = 0
        self._last_y = 0
        self._event = TouchEvent(0, 0, TouchEvent.UP)

    def poll(self):
        if self._touch is None:
            return None

        result = None
        if hasattr(self._touch, "touches"):
            result = self._touch.touches()
        elif hasattr(self._touch, "get_touch"):
            result = self._touch.get_touch()

        if result is not None:
            x, y = result
            self._last_x = int(x)
            self._last_y = int(y)

            if not self._pressed:
                self._pressed = True
                return self._event.set(self._last_x, self._last_y, TouchEvent.DOWN)

            return self._event.set(self._last_x, self._last_y, TouchEvent.MOVE)

        if self._pressed:
            self._pressed = False
            return self._event.set(self._last_x, self._last_y, TouchEvent.UP)

        return None
