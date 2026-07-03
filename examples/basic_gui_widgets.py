"""Minimal GUI demo using ugraphics widgets.

Expected interfaces:
- display: clear, fill_rect, draw_rect, draw_text, draw_line, draw_bitmap
- touch_input: touches() -> (x, y) or None

When run directly on device, this example initializes:
- ILI9341 display driver
- XPT2046 touch driver
- TouchInput event queue

Rendering model:
- Screen-based widget tree (`ugraphics.gui.Screen`)
- App-based runtime (`ugraphics.gui.App`)
- two tasks (touch + render)
- dirty redraw with buffered canvas in a single bitmap flush
"""

try:
    import uasyncio as asyncio
except Exception:
    import asyncio

from ugraphics.gui.app import App
from ugraphics.gui.metrics import create_serial_metrics_hook
from ugraphics.gui.screen import Screen
from ugraphics.gui.touch_event import TouchEvent
from ugraphics.gui.widgets.button import Button
from ugraphics.gui.widgets.buffered_canvas import BufferedCanvas
from ugraphics.gui.widgets.label import Label
from ugraphics.gui.widgets.text_input import TextInput
from ugraphics.gui.widgets.virtual_keyboard import VirtualKeyboard


class BasicScreen(Screen):
    __slots__ = (
        "header",
        "stats",
        "input_box",
        "button",
        "canvas",
        "keyboard",
        "draw_count",
    )

    def __init__(self, width=240, height=320, background=0x0000):
        super().__init__(name="basic", background=background, width=width, height=height)
        self.draw_count = 0

        self.header = Label("uGUI demo", x=8, y=8, color=0xFFFF, bg=background)
        self.header.width = 220
        self.header.height = 12

        self.stats = Label("frm:0 lat:0 heap:-", x=8, y=250, color=0x7BEF, bg=background)
        self.stats.width = 220
        self.stats.height = 12

        self.input_box = TextInput(
            x=8,
            y=24,
            width=140,
            height=24,
            placeholder="type text",
            max_length=18,
            bg_color=background,
            border_color=0x7BEF,
            focus_color=0xFFFF,
            text_color=0xFFFF,
            placeholder_color=0x7BEF,
        )
        self.button = Button(
            text="OK",
            x=156,
            y=24,
            width=56,
            height=24,
            on_click=self._on_button_click,
            bg_color=0x39E7,
            pressed_color=0x2104,
            text_color=0xFFFF,
            border_color=0xFFFF,
        )
        self.canvas = BufferedCanvas(
            x=8,
            y=56,
            width=220,
            height=60,
            bg_color=0x0010,
            on_draw=self._draw_canvas,
        )
        self.keyboard = VirtualKeyboard(
            x=8,
            y=124,
            width=220,
            height=120,
            target=self.input_box,
            on_submit=self._on_submit,
            key_bg=0x1082,
            key_pressed_bg=0x0841,
            key_text_color=0xFFFF,
            border_color=0x7BEF,
        )

        self.add(self.header)
        self.add(self.stats)
        self.add(self.input_box)
        self.add(self.button)
        self.add(self.canvas)
        self.add(self.keyboard)

    def _on_button_click(self, _button):
        text = self.input_box.value.strip()
        self.header.text = text if text else "uGUI demo"
        self.button.invalidate()
        self.canvas.redraw()

    def _on_submit(self, _input_box):
        self._on_button_click(self.button)

    def _draw_canvas(self, display, canvas):
        self.draw_count += 1

        x0 = 4
        y0 = 6

        display.draw_rect(0, 0, canvas.width, canvas.height, 0x7BEF)
        display.draw_text(x0, y0, "type below and tap OK", 0xFFFF, canvas.bg_color)
        display.draw_text(x0, y0 + 12, "draw#{}".format(self.draw_count), 0xFFFF, canvas.bg_color)

    def on_touch(self, event):
        if event.type == TouchEvent.DOWN and not self.input_box.contains(event.x, event.y):
            self.input_box.set_focus(False)
        handled = super().on_touch(event)
        if handled and event.type == TouchEvent.UP:
            self.canvas.redraw()
        return handled

    def update_stats(self, snapshot):
        rendered = int(snapshot.get("frames_rendered", 0))
        avg_frame = int(snapshot.get("avg_frame_ms", 0))
        avg_lat = int(snapshot.get("avg_touch_to_render_ms", 0))
        heap_free = int(snapshot.get("heap_free_bytes", -1))
        if heap_free >= 0:
            heap_k = heap_free // 1024
            heap_text = "{}k".format(heap_k)
        else:
            heap_text = "-"
        self.stats.text = "frm:{} {}ms lat:{}ms h:{}".format(rendered, avg_frame, avg_lat, heap_text)


async def _sleep_ms(duration):
    fn = getattr(asyncio, "sleep_ms", None)
    if fn is not None:
        await fn(duration)
        return

    await asyncio.sleep(duration / 1000)


async def _touch_task(app, dirty_event):
    while True:
        changed = app.process_input_once()
        if changed:
            dirty_event.set()

        await _sleep_ms(10)


async def _render_task(app, ticks_ms, dirty_event):
    app.render_once()

    while True:
        _ = ticks_ms() if ticks_ms is not None else 0

        app.render_once()
        app.maybe_emit_metrics()

        await dirty_event.wait()
        dirty_event.clear()


async def run_gui_loop(display, touch_input=None, ticks_ms=None):
    screen = BasicScreen(width=240, height=320, background=0x0000)

    serial_hook = create_serial_metrics_hook(prefix="UGFX")

    def on_metrics(snapshot):
        screen.update_stats(snapshot)
        serial_hook(snapshot)

    app = App(
        renderer=display,
        touch=touch_input,
        screen=screen,
        frame_delay_ms=5,
        metrics_enabled=True,
        metrics_interval_ms=1000,
        metrics_hook=on_metrics,
    )
    dirty_event = asyncio.Event()

    touch_runner = asyncio.create_task(_touch_task(app, dirty_event))
    render_runner = asyncio.create_task(_render_task(app, ticks_ms, dirty_event))

    try:
        await asyncio.gather(touch_runner, render_runner)
    finally:
        touch_runner.cancel()
        render_runner.cancel()


def run_gui_loop_sync(display, touch_input=None, ticks_ms=None):
    asyncio.run(run_gui_loop(display, touch_input=touch_input, ticks_ms=ticks_ms))


if __name__ == "__main__":
    import time
    from machine import Pin, SPI

    from ili9341_xpt2046.display.display import Display
    from ili9341_xpt2046.display.drivers.ili9341 import ILI9341Driver
    from ili9341_xpt2046.input.touch import TouchInput
    from ili9341_xpt2046.input.xpt2046 import XPT2046Touch

    DISPLAY_WIDTH = 240
    DISPLAY_HEIGHT = 320
    DISPLAY_ROTATION = 180

    hspi = SPI(
        1,
        baudrate=40000000,
        sck=Pin(14),
        mosi=Pin(13),
        miso=Pin(12),
    )

    tspi = SPI(
        2,
        baudrate=1000000,
        sck=Pin(25),
        mosi=Pin(32),
        miso=Pin(39),
    )

    driver = ILI9341Driver(
        hspi,
        cs=Pin(15, Pin.OUT),
        dc=Pin(2, Pin.OUT),
        rst=Pin(27, Pin.OUT),
        width=DISPLAY_WIDTH,
        height=DISPLAY_HEIGHT,
        rotation=DISPLAY_ROTATION,
    )

    display = Display(driver)
    touch_queue = TouchInput()

    def on_touch(x, y):
        touch_queue.push(x, y)

    _touch = XPT2046Touch(
        tspi,
        cs=Pin(33, Pin.OUT),
        int_pin=Pin(36),
        int_handler=on_touch,
        width=DISPLAY_WIDTH,
        height=DISPLAY_HEIGHT,
        invert_x=True,
        invert_y=True,
    )

    def ticks_ms():
        fn = getattr(time, "ticks_ms", None)
        if fn is not None:
            return fn()

        return int(time.time() * 1000)

    run_gui_loop_sync(display, touch_queue, ticks_ms=ticks_ms)