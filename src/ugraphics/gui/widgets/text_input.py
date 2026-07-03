"""Single-line text input widget for ugraphics.gui."""

from ugraphics.gui.touch_event import TouchEvent
from ugraphics.gui.widget import Widget


class TextInput(Widget):
    __slots__ = (
        "_value",
        "placeholder",
        "max_length",
        "focused",
        "text_color",
        "placeholder_color",
        "bg_color",
        "border_color",
        "focus_color",
    )

    def __init__(
        self,
        x=0,
        y=0,
        width=120,
        height=24,
        value="",
        placeholder="",
        max_length=32,
        text_color=0xFFFF,
        placeholder_color=0x7BEF,
        bg_color=0x0000,
        border_color=0x8410,
        focus_color=0xFFFF,
    ):
        super().__init__(x=x, y=y, width=width, height=height)
        self._value = str(value)
        self.placeholder = str(placeholder)
        self.max_length = int(max_length)
        self.focused = False
        self.text_color = int(text_color)
        self.placeholder_color = int(placeholder_color)
        self.bg_color = int(bg_color)
        self.border_color = int(border_color)
        self.focus_color = int(focus_color)

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, text):
        new_value = str(text)
        if len(new_value) > self.max_length:
            new_value = new_value[: self.max_length]
        if new_value == self._value:
            return
        self._value = new_value
        self.invalidate()

    def set_focus(self, value=True):
        value = bool(value)
        if self.focused == value:
            return
        self.focused = value
        self.invalidate()

    def clear(self):
        self.value = ""

    def backspace(self):
        if self._value:
            self.value = self._value[:-1]

    def insert(self, text):
        if not text:
            return

        room = self.max_length - len(self._value)
        if room <= 0:
            return

        self.value = self._value + str(text)[:room]

    def on_touch(self, event):
        if not self.enabled:
            return False

        if event.type != TouchEvent.DOWN:
            return self.focused and self.contains(event.x, event.y)

        focused = self.contains(event.x, event.y)
        self.set_focus(focused)
        return focused

    def draw(self, display):
        if not self.visible:
            return

        ax = self.absolute_x
        ay = self.absolute_y

        display.fill_rect(ax, ay, self.width, self.height, self.bg_color)
        edge = self.focus_color if self.focused else self.border_color
        display.draw_rect(ax, ay, self.width, self.height, edge)

        if self._value:
            text = self._value
            color = self.text_color
        else:
            text = self.placeholder
            color = self.placeholder_color

        max_chars = max(0, (self.width - 6) // 8)
        if len(text) > max_chars:
            text = text[-max_chars:]

        text_y = ay + max(0, (self.height - 8) // 2)
        display.draw_text(ax + 3, text_y, text, color, self.bg_color)
        self.validate()
