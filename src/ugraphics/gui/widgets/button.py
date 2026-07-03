"""Button widget for ugraphics.gui."""

from ugraphics.gui.touch_event import TouchEvent
from ugraphics.gui.widget import Widget


class Button(Widget):
    __slots__ = (
        "text",
        "on_click",
        "text_color",
        "bg_color",
        "pressed_color",
        "border_color",
        "pressed",
    )

    def __init__(
        self,
        text="Button",
        x=0,
        y=0,
        width=80,
        height=24,
        on_click=None,
        text_color=0xFFFF,
        bg_color=0x39E7,
        pressed_color=0x2104,
        border_color=0xFFFF,
    ):
        super().__init__(x=x, y=y, width=width, height=height)
        self.text = str(text)
        self.on_click = on_click
        self.text_color = int(text_color)
        self.bg_color = int(bg_color)
        self.pressed_color = int(pressed_color)
        self.border_color = int(border_color)
        self.pressed = False

    def _set_pressed(self, value):
        value = bool(value)
        if self.pressed == value:
            return
        self.pressed = value
        self.invalidate()

    def on_touch(self, event):
        if not self.enabled:
            return False

        inside = self.contains(event.x, event.y)

        if event.type == TouchEvent.DOWN:
            if inside:
                self._set_pressed(True)
                return True
            return False

        if event.type == TouchEvent.MOVE:
            if self.pressed and not inside:
                self._set_pressed(False)
                return True
            return self.pressed

        if event.type == TouchEvent.UP:
            was_pressed = self.pressed
            self._set_pressed(False)
            if was_pressed and inside and self.on_click is not None:
                self.on_click(self)
                return True
            return was_pressed or inside

        return False

    def draw(self, display):
        if not self.visible:
            return

        ax = self.absolute_x
        ay = self.absolute_y
        fill = self.pressed_color if self.pressed else self.bg_color

        display.fill_rect(ax, ay, self.width, self.height, fill)
        display.draw_rect(ax, ay, self.width, self.height, self.border_color)

        text_w = len(self.text) * 8
        tx = ax + max(0, (self.width - text_w) // 2)
        ty = ay + max(0, (self.height - 8) // 2)
        display.draw_text(tx, ty, self.text, self.text_color, fill)
        self.validate()
