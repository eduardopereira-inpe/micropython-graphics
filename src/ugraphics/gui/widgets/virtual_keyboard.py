"""Virtual keyboard widget for ugraphics.gui."""

from ugraphics.gui.touch_event import TouchEvent
from ugraphics.gui.widget import Widget


class VirtualKeyboard(Widget):
    __slots__ = (
        "_rows",
        "_target",
        "on_submit",
        "key_bg",
        "key_pressed_bg",
        "key_text_color",
        "border_color",
        "_pressed_index",
        "_pressed_key",
    )

    KEY_BACKSPACE = "BS"
    KEY_SPACE = "SPACE"
    KEY_OK = "OK"

    def __init__(
        self,
        x=0,
        y=0,
        width=220,
        height=120,
        target=None,
        on_submit=None,
        key_bg=0x1082,
        key_pressed_bg=0x0841,
        key_text_color=0xFFFF,
        border_color=0x7BEF,
    ):
        super().__init__(x=x, y=y, width=width, height=height)
        self._rows = (
            "QWERTYUIOP",
            "ASDFGHJKL",
            "ZXCVBNM",
            ("SPACE", "BS", "OK"),
        )
        self._target = target
        self.on_submit = on_submit
        self.key_bg = int(key_bg)
        self.key_pressed_bg = int(key_pressed_bg)
        self.key_text_color = int(key_text_color)
        self.border_color = int(border_color)
        self._pressed_index = -1
        self._pressed_key = None

    def set_target(self, target):
        self._target = target

    def _row_count(self):
        return len(self._rows)

    def _row_height(self):
        count = self._row_count()
        return self.height // count if count > 0 else self.height

    def _row_keys(self, row_idx):
        row = self._rows[row_idx]
        if isinstance(row, str):
            return tuple(row)
        return tuple(row)

    def _key_at(self, x, y):
        if not self.contains(x, y):
            return None, -1

        ax = self.absolute_x
        ay = self.absolute_y
        local_x = int(x) - ax
        local_y = int(y) - ay

        row_h = self._row_height()
        if row_h <= 0:
            return None, -1

        row_idx = local_y // row_h
        if row_idx < 0 or row_idx >= self._row_count():
            return None, -1

        keys = self._row_keys(row_idx)
        if not keys:
            return None, -1

        key_w = self.width // len(keys)
        if key_w <= 0:
            return None, -1

        col_idx = local_x // key_w
        if col_idx < 0:
            return None, -1
        if col_idx >= len(keys):
            col_idx = len(keys) - 1

        key_idx = row_idx * 100 + col_idx
        return keys[col_idx], key_idx

    def _apply_key(self, key):
        target = self._target
        if target is None:
            return

        if key == self.KEY_BACKSPACE:
            if hasattr(target, "backspace"):
                target.backspace()
            return

        if key == self.KEY_SPACE:
            if hasattr(target, "insert"):
                target.insert(" ")
            return

        if key == self.KEY_OK:
            if self.on_submit is not None:
                self.on_submit(target)
            return

        if hasattr(target, "insert"):
            target.insert(key)

    def on_touch(self, event):
        if not self.enabled or not self.visible:
            return False

        key, key_idx = self._key_at(event.x, event.y)

        if event.type == TouchEvent.DOWN:
            if key is None:
                return False
            self._pressed_index = key_idx
            self._pressed_key = key
            self.invalidate()
            return True

        if event.type == TouchEvent.MOVE:
            if self._pressed_index < 0:
                return False
            if key_idx != self._pressed_index:
                self._pressed_index = -1
                self._pressed_key = None
                self.invalidate()
            return True

        if event.type == TouchEvent.UP:
            if self._pressed_index < 0:
                return key is not None

            pressed_key = self._pressed_key
            pressed_idx = self._pressed_index
            self._pressed_index = -1
            self._pressed_key = None
            self.invalidate()

            if key is not None and key_idx == pressed_idx and pressed_key is not None:
                self._apply_key(pressed_key)
                return True

            return key is not None

        return False

    def _draw_key(self, display, x, y, w, h, text, pressed=False):
        fill = self.key_pressed_bg if pressed else self.key_bg
        display.fill_rect(x, y, w, h, fill)
        display.draw_rect(x, y, w, h, self.border_color)

        label = text
        if text == self.KEY_SPACE:
            label = "SP"

        text_w = len(label) * 8
        tx = x + max(0, (w - text_w) // 2)
        ty = y + max(0, (h - 8) // 2)
        display.draw_text(tx, ty, label, self.key_text_color, fill)

    def draw(self, display):
        if not self.visible:
            return

        ax = self.absolute_x
        ay = self.absolute_y

        row_h = self._row_height()
        for row_idx in range(self._row_count()):
            keys = self._row_keys(row_idx)
            if not keys:
                continue

            key_w = self.width // len(keys)
            row_y = ay + row_idx * row_h
            for col_idx in range(len(keys)):
                key_x = ax + col_idx * key_w
                key = keys[col_idx]
                key_idx = row_idx * 100 + col_idx
                pressed = key_idx == self._pressed_index
                self._draw_key(display, key_x, row_y, key_w, row_h, key, pressed=pressed)

        self.validate()
