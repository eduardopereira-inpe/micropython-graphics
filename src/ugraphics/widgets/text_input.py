"""Minimal single-line text input widget."""

from ugraphics.widgets.widget import Widget


class TextInput(Widget):
    __slots__ = (
        "value",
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
        self.value = str(value)
        self.placeholder = str(placeholder)
        self.max_length = int(max_length)
        self.focused = False
        self.text_color = int(text_color)
        self.placeholder_color = int(placeholder_color)
        self.bg_color = int(bg_color)
        self.border_color = int(border_color)
        self.focus_color = int(focus_color)

    def contains(self, px, py):
        px = int(px)
        py = int(py)
        return self.x <= px < (self.x + self.width) and self.y <= py < (self.y + self.height)

    def set_focus(self, value=True):
        self.focused = bool(value)

    def clear(self):
        self.value = ""

    def backspace(self):
        if self.value:
            self.value = self.value[:-1]

    def insert(self, text):
        if not text:
            return

        room = self.max_length - len(self.value)
        if room <= 0:
            return

        self.value += str(text)[:room]

    def draw(self, display):
        if not self.visible:
            return

        display.fill_rect(self.x, self.y, self.width, self.height, self.bg_color)
        edge = self.focus_color if self.focused else self.border_color
        display.draw_rect(self.x, self.y, self.width, self.height, edge)

        if self.value:
            text = self.value
            color = self.text_color
        else:
            text = self.placeholder
            color = self.placeholder_color

        # Keep text inside the widget width.
        max_chars = max(0, (self.width - 6) // 8)
        if len(text) > max_chars:
            text = text[-max_chars:]

        display.draw_text(self.x + 3, self.y + max(0, (self.height - 8) // 2), text, color, self.bg_color)
