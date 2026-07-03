"""Touch-driven cat sprite demo using micropython-ugraphics and ili9341_xpt2046.

This example is the direct successor of the old CYDGUI reference:
- uses a real sprite sheet from examples/assets
- reads touch from XPT2046
- moves the sprite toward the touched point
- falls back to autonomous motion after inactivity

Adjust display rotation and touch calibration for your board if needed.
"""

import random
import time
from math import sqrt

from machine import Pin, SPI

try:
    from framebuf import FrameBuffer, RGB565
except Exception:
    FrameBuffer = None
    RGB565 = None

from ili9341_xpt2046.display.display import Display, color565
from ili9341_xpt2046.display.drivers.ili9341 import ILI9341Driver
from ili9341_xpt2046.input.xpt2046 import XPT2046Touch

from ugraphics.animation.animation import Animation, AnimationMode
from ugraphics.sprites.sprite import Sprite
from ugraphics.sprites.spriteatlas import SpriteAtlas
from ugraphics.sprites.spritesheet import SpriteSheet


SPEED = 0.5
IDLE_TIMEOUT = 10000

DISPLAY_WIDTH = 240
DISPLAY_HEIGHT = 320
DISPLAY_ROTATION = 180

PIN_SCK = 14
PIN_MOSI = 13
PIN_MISO = 12
PIN_CS = 15
PIN_DC = 2
PIN_RST = 27
PIN_BL = 21

TOUCH_SCK = 25
TOUCH_MOSI = 32
TOUCH_MISO = 39
TOUCH_CS = 33
TOUCH_INT = 36
TOUCH_INVERT_X = True
TOUCH_INVERT_Y = True
TOUCH_ROTATION = 0
TOUCH_SAMPLES = 5

BACKGROUND = color565(0, 0, 0)
TEXT_COLOR = color565(180, 220, 255)
SHOW_STATUS = False


def ticks_ms():
    fn = getattr(time, "ticks_ms", None)
    if fn is not None:
        return fn()

    return int(time.time() * 1000)


def ticks_diff(current, previous):
    fn = getattr(time, "ticks_diff", None)
    if fn is not None:
        return fn(current, previous)

    return current - previous


def sleep_ms(duration):
    fn = getattr(time, "sleep_ms", None)
    if fn is not None:
        fn(duration)
        return

    time.sleep(duration / 1000)


def make_solid_bitmap(width, height, color):
    pixel_hi = (color >> 8) & 0xFF
    pixel_lo = color & 0xFF
    pixel = bytes((pixel_hi, pixel_lo))
    return pixel * (int(width) * int(height))


def draw_text_oriented(display, x, y, text, color, bg):
    if not text:
        return

    if FrameBuffer is None or RGB565 is None:
        display.draw_text(x, y, text, color, bg)
        return

    width = len(text) * 8
    height = 8
    buffer = bytearray(width * height * 2)

    framebuffer = FrameBuffer(buffer, width, height, RGB565)
    if bg is not None:
        framebuffer.fill(bg)

    framebuffer.text(text, 0, 0, color)

    if DISPLAY_ROTATION == 180:
        display.draw_bitmap_transformed(x, y, buffer, width, height, flip_x=True, flip_y=False)
        return

    display.draw_bitmap(x, y, buffer, width, height)


def resolve_asset_path():
    candidates = (
        "assets/cat_spritesheet.rgb565",
        "examples/assets/cat_spritesheet.rgb565",
        "cat_spritesheet.rgb565",
    )

    for path in candidates:
        try:
            with open(path, "rb"):
                return path
        except OSError:
            pass

    raise OSError("cat_spritesheet.rgb565 not found in examples/assets")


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

    backlight = Pin(PIN_BL, Pin.OUT)
    backlight.value(1)

    return Display(driver)


def make_touch():
    spi = SPI(
        2,
        baudrate=1000000,
        sck=Pin(TOUCH_SCK),
        mosi=Pin(TOUCH_MOSI),
        miso=Pin(TOUCH_MISO),
    )

    return XPT2046Touch(
        spi,
        cs=Pin(TOUCH_CS, Pin.OUT),
        int_pin=Pin(TOUCH_INT),
        width=DISPLAY_WIDTH,
        height=DISPLAY_HEIGHT,
        invert_x=TOUCH_INVERT_X,
        invert_y=TOUCH_INVERT_Y,
        rotation=TOUCH_ROTATION,
    )


def build_sprite():
    sheet = SpriteSheet(
        path=resolve_asset_path(),
        frame_width=32,
        frame_height=32,
        sheet_width=192,
        sheet_height=96,
        cache_size=8,
    )

    atlas = SpriteAtlas()
    atlas.add(
        Animation.row(
            sheet,
            name="idle",
            row=0,
            start=0,
            count=4,
            fps=3,
            mode=AnimationMode.LOOP,
        )
    )
    atlas.add(
        Animation.row(
            sheet,
            name="sleeping",
            row=1,
            start=0,
            count=2,
            fps=2,
            mode=AnimationMode.LOOP,
        )
    )
    atlas.add(
        Animation.row(
            sheet,
            name="walk",
            row=2,
            start=0,
            count=2,
            fps=3,
            mode=AnimationMode.LOOP,
        )
    )

    sprite = Sprite(
        sheet=sheet,
        atlas=atlas,
        x=100,
        y=DISPLAY_HEIGHT // 2,
        opaque=True,
    )
    sprite.play("walk")
    sprite.set_velocity(vx=0.1, vy=0.0)
    return sheet, sprite


def update_velocity(sprite, target_x, target_y):
    dx = target_x - sprite.x
    dy = target_y - sprite.y
    distance = sqrt(dx * dx + dy * dy)

    if distance < 2:
        return 0.0, 0.0

    return (SPEED * dx / distance, SPEED * dy / distance)


def random_velocity():
    x_dir = random.randint(-1, 1)
    y_dir = random.randint(-1, 1)
    return (x_dir * random.random() * 0.5, y_dir * random.random() * 0.5)


def map_touch_to_target(point, frame_width, frame_height):
    if point is None:
        return None

    x, y = point
    x = DISPLAY_WIDTH - 1 - x

    y -= frame_height // 2
    x += frame_width

    y = min(max(y, 0), DISPLAY_HEIGHT)
    x = min(max(x, 0), DISPLAY_WIDTH)

    return (DISPLAY_WIDTH - x - 1, y)


def draw_status(display):
    if not SHOW_STATUS:
        return

    display.fill_rect(0, 0, DISPLAY_WIDTH, 12, BACKGROUND)
    draw_text_oriented(display, 0, 0, "touch to move cat", TEXT_COLOR, BACKGROUND)


def clear_previous(display, previous, frame, clear_bitmap):
    if previous is None or frame is None or clear_bitmap is None:
        return

    display.draw_bitmap(previous[0], previous[1], clear_bitmap, frame.width, frame.height)


def main():
    display = make_display()
    touch = make_touch()
    sheet, sprite = build_sprite()

    target = None
    is_walking = True
    last_activity = ticks_ms()
    previous_xy = None

    display.clear(BACKGROUND)
    draw_status(display)
    clear_bitmap = make_solid_bitmap(32, 32, BACKGROUND)

    try:
        while True:
            now = ticks_ms()
            sprite.update(now)
            frame = sprite.frame

            if frame is None:
                sleep_ms(20)
                continue

            clear_previous(display, previous_xy, frame, clear_bitmap)

            if touch.touched:
                try:
                    target = map_touch_to_target(
                        touch.get_touch(samples=TOUCH_SAMPLES),
                        frame.width,
                        frame.height,
                    )
                    if target is not None:
                        last_activity = now
                except Exception:
                    pass

            if target is not None:
                vx, vy = update_velocity(sprite, target[0], target[1])
                sprite.set_velocity(vx, vy)

                if abs(target[0] - sprite.x) < 2 and abs(target[1] - sprite.y) < 2:
                    sprite.set_velocity(0.0, 0.0)
                    target = None

            if sprite.x >= DISPLAY_WIDTH - frame.width or sprite.x <= 0:
                sprite.reverse_x()

            top_limit = 12 if SHOW_STATUS else 0
            if sprite.y >= DISPLAY_HEIGHT - frame.height or sprite.y <= top_limit:
                sprite.reverse_y()

            hflip = sprite.vx < 0
            moving = sprite.vx != 0 or sprite.vy != 0

            if moving and not is_walking:
                sprite.play("walk")
                is_walking = True
            elif not moving and is_walking:
                if random.choice((True, False)):
                    sprite.play(random.choice(("idle", "sleeping")))
                    is_walking = False
                else:
                    vx, vy = random_velocity()
                    sprite.set_velocity(vx, vy)

            if ticks_diff(now, last_activity) > IDLE_TIMEOUT:
                last_activity = now
                vx, vy = random_velocity()
                sprite.set_velocity(vx, vy)

                if vx != 0 or vy != 0:
                    sprite.play("walk")
                    is_walking = True

            sprite.set_flip(horizontal=hflip, vertical=False)
            display.draw_bitmap(sprite.x, sprite.y, frame.buffer, frame.width, frame.height)
            previous_xy = (sprite.x, sprite.y)
            sleep_ms(20)
    finally:
        sheet.close()


main()
