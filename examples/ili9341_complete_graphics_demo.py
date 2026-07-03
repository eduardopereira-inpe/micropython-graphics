"""Complete micropython-ugraphics demo using micropython-ili9341-xpt2046.

This example shows:
- Real ILI9341 display initialization via SPI
- Scene + layer + animated sprite from micropython-ugraphics
- Runtime-generated RGB565 sprite sheet (no external assets needed)

Adjust pin mapping for your board before running.
"""

from machine import Pin, SPI
from time import sleep_ms, ticks_ms

from ili9341_xpt2046.display.display import Display, color565
from ili9341_xpt2046.display.drivers.ili9341 import ILI9341Driver

from ugraphics.animation.animation import Animation
from ugraphics.backgrounds.solid import SolidBackground
from ugraphics.scene.scene import Scene
from ugraphics.scene.scene_manager import SceneManager
from ugraphics.sprites.sprite import Sprite
from ugraphics.sprites.spriteatlas import SpriteAtlas
from ugraphics.sprites.spritesheet import SpriteSheet


# Pin map example for CYD/ESP32-style wiring.
DISPLAY_WIDTH = 240
DISPLAY_HEIGHT = 320
DISPLAY_ROTATION = 180

PIN_SCK = 14
PIN_MOSI = 13
PIN_MISO = 12
PIN_CS = 15
PIN_DC = 2
PIN_RST = 27


def make_display():
    spi = SPI(
        1,
        baudrate=40000000,
        sck=Pin(PIN_SCK),
        mosi=Pin(PIN_MOSI),
        miso=Pin(PIN_MISO),
    )

    driver = ILI9341Driver(
        spi,
        cs=Pin(PIN_CS, Pin.OUT),
        dc=Pin(PIN_DC, Pin.OUT),
        rst=Pin(PIN_RST, Pin.OUT),
        width=DISPLAY_WIDTH,
        height=DISPLAY_HEIGHT,
        rotation=DISPLAY_ROTATION,
    )

    return Display(driver)


def _write_pixel(buf, offset, color):
    buf[offset] = (color >> 8) & 0xFF
    buf[offset + 1] = color & 0xFF


def _draw_rect(frame, frame_w, x, y, w, h, color):
    for py in range(y, y + h):
        row = py * frame_w * 2
        for px in range(x, x + w):
            i = row + (px * 2)
            _write_pixel(frame, i, color)


def _draw_border(frame, frame_w, frame_h, color):
    for x in range(frame_w):
        _write_pixel(frame, x * 2, color)
        _write_pixel(frame, ((frame_h - 1) * frame_w + x) * 2, color)

    for y in range(frame_h):
        _write_pixel(frame, (y * frame_w) * 2, color)
        _write_pixel(frame, (y * frame_w + (frame_w - 1)) * 2, color)


def _draw_eyes(frame, frame_w, eye_color):
    _draw_rect(frame, frame_w, 8, 10, 4, 4, eye_color)
    _draw_rect(frame, frame_w, 20, 10, 4, 4, eye_color)


def _build_frame(width, height, body_color, eye_color, border_color, mouth_offset):
    frame = bytearray(width * height * 2)

    _draw_border(frame, width, height, border_color)
    _draw_rect(frame, width, 4, 4, width - 8, height - 8, body_color)
    _draw_eyes(frame, width, eye_color)
    _draw_rect(frame, width, 11 + mouth_offset, 22, 10, 3, border_color)

    return frame


def ensure_demo_sheet(path):
    frame_w = 32
    frame_h = 32
    frame_count = 4

    cyan = color565(0, 180, 180)
    blue = color565(40, 80, 220)
    green = color565(70, 170, 70)
    yellow = color565(230, 190, 40)
    white = color565(240, 240, 240)
    black = color565(8, 8, 8)

    frames = [
        _build_frame(frame_w, frame_h, cyan, white, black, 0),
        _build_frame(frame_w, frame_h, blue, white, black, 1),
        _build_frame(frame_w, frame_h, green, white, black, 2),
        _build_frame(frame_w, frame_h, yellow, black, black, 1),
    ]

    with open(path, "wb") as file:
        for frame in frames:
            file.write(frame)

    return frame_w, frame_h, frame_count


class SpriteNode:
    __slots__ = ("sprite", "visible")

    def __init__(self, sprite):
        self.sprite = sprite
        self.visible = True

    def update(self, now):
        self.sprite.update(now)

    def draw(self, display):
        frame = self.sprite.frame
        if frame is None:
            return

        display.draw_bitmap(self.sprite.x, self.sprite.y, frame.buffer, frame.width, frame.height)


class Bouncer:
    __slots__ = ("sprite", "screen_w", "screen_h")

    def __init__(self, sprite, screen_w, screen_h):
        self.sprite = sprite
        self.screen_w = int(screen_w)
        self.screen_h = int(screen_h)

    def update(self, now):
        del now

        frame = self.sprite.frame
        if frame is None:
            return

        x = self.sprite.x
        y = self.sprite.y
        w = frame.width
        h = frame.height

        if x <= 0:
            self.sprite.set_velocity(abs(self.sprite.vx), self.sprite.vy)
            self.sprite.set_flip(horizontal=False)
        elif x + w >= self.screen_w:
            self.sprite.set_velocity(-abs(self.sprite.vx), self.sprite.vy)
            self.sprite.set_flip(horizontal=True)

        if y <= 0:
            self.sprite.set_velocity(self.sprite.vx, abs(self.sprite.vy))
        elif y + h >= self.screen_h:
            self.sprite.set_velocity(self.sprite.vx, -abs(self.sprite.vy))


class DemoApp:
    __slots__ = ("display", "scene_manager", "sheet")

    def __init__(self, display):
        self.display = display
        self.scene_manager = None
        self.sheet = None

    def build(self):
        sheet_path = "cat_spritesheet.rgb565"
        frame_w, frame_h, frame_count = ensure_demo_sheet(sheet_path)

        self.sheet = SpriteSheet(
            path=sheet_path,
            frame_width=frame_w,
            frame_height=frame_h,
            sheet_width=frame_w * frame_count,
            sheet_height=frame_h,
            cache_size=8,
        )

        atlas = SpriteAtlas()
        atlas.add(Animation.row(self.sheet, name="walk", row=0, count=frame_count, fps=7))

        sprite = Sprite(
            sheet=self.sheet,
            atlas=atlas,
            x=(self.display.width // 2) - (frame_w // 2),
            y=(self.display.height // 2) - (frame_h // 2),
        )
        sprite.set_velocity(1.5, 1.0)
        sprite.play("walk")

        scene = Scene(name="main", background=SolidBackground(color565(12, 18, 28)))
        layer = scene.add_layer()
        layer.add(Bouncer(sprite, self.display.width, self.display.height))
        layer.add(SpriteNode(sprite))

        manager = SceneManager()
        manager.register(scene)
        manager.set_current("main")

        self.scene_manager = manager

    def run(self):
        if self.scene_manager is None:
            self.build()

        while True:
            now = ticks_ms()
            self.scene_manager.update(now)
            self.scene_manager.draw(self.display)
            sleep_ms(16)

    def close(self):
        if self.sheet is not None:
            self.sheet.close()
            self.sheet = None


def main():
    display = make_display()
    display.clear(color565(0, 0, 0))

    app = DemoApp(display)

    try:
        app.run()
    finally:
        app.close()


main()
