"""Minimal clickable button widget."""

from ugraphics.widgets.widget import Widget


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

    def contains(self, px, py):
        px = int(px)
        py = int(py)
        return self.x <= px < (self.x + self.width) and self.y <= py < (self.y + self.height)

    def handle_touch(self, px, py, pressed=True):
        inside = self.contains(px, py)

        if pressed and inside:
            self.pressed = True
            return True

        was_pressed = self.pressed
        self.pressed = False

        if was_pressed and inside and self.on_click is not None:
            self.on_click(self)
            return True

        return inside

    def draw(self, display):
        if not self.visible:
            return

        fill = self.pressed_color if self.pressed else self.bg_color
        display.fill_rect(self.x, self.y, self.width, self.height, fill)
        display.draw_rect(self.x, self.y, self.width, self.height, self.border_color)

        text_w = len(self.text) * 8
        tx = self.x + max(0, (self.width - text_w) // 2)
        ty = self.y + max(0, (self.height - 8) // 2)
        display.draw_text(tx, ty, self.text, self.text_color, fill)
