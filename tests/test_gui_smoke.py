import os
import sys
import types
import unittest


ROOT = os.path.dirname(os.path.dirname(__file__))
SRC = os.path.join(ROOT, "src")
if SRC not in sys.path:
    sys.path.insert(0, SRC)

# Avoid executing ugraphics/__init__.py on CPython test runs.
if "ugraphics" not in sys.modules:
    pkg = types.ModuleType("ugraphics")
    pkg.__path__ = [os.path.join(SRC, "ugraphics")]
    sys.modules["ugraphics"] = pkg

from ugraphics.gui.app import App
from ugraphics.gui.events import EventDispatcher
from ugraphics.gui.metrics import create_serial_metrics_hook
from ugraphics.gui.metrics import format_metrics_line
from ugraphics.gui.screen import Screen
from ugraphics.gui.touch_event import TouchEvent
from ugraphics.gui.widgets.button import Button
from ugraphics.gui.widgets.buffered_canvas import BufferedCanvas
from ugraphics.gui.widgets.text_input import TextInput
from ugraphics.gui.widgets.virtual_keyboard import VirtualKeyboard


class FakeTouch:
    def __init__(self, points):
        self._points = list(points)

    def touches(self):
        if not self._points:
            return None
        return self._points.pop(0)


class FakeDisplay:
    def __init__(self):
        self.ops = []

    def clear(self, color):
        self.ops.append(("clear", int(color)))

    def fill_rect(self, x, y, w, h, color):
        self.ops.append(("fill_rect", int(x), int(y), int(w), int(h), int(color)))

    def draw_rect(self, x, y, w, h, color):
        self.ops.append(("draw_rect", int(x), int(y), int(w), int(h), int(color)))

    def draw_text(self, x, y, text, color, bg=None):
        self.ops.append(("draw_text", int(x), int(y), str(text), int(color), bg))

    def draw_bitmap(self, x, y, bitmap, w, h):
        self.ops.append(("draw_bitmap", int(x), int(y), int(w), int(h), len(bitmap)))

    def flush(self):
        self.ops.append(("flush",))


def _event(x, y, kind):
    return TouchEvent(x, y, kind)


class GuiSmokeTests(unittest.TestCase):
    def test_event_dispatcher_down_move_up_sequence(self):
        dispatcher = EventDispatcher(FakeTouch([(10, 20), (12, 22), None]))

        types_seen = []
        for _ in range(3):
            ev = dispatcher.poll()
            self.assertIsNotNone(ev)
            types_seen.append(ev.type)

        self.assertEqual(types_seen, [TouchEvent.DOWN, TouchEvent.MOVE, TouchEvent.UP])

    def test_button_click_triggers_callback_once(self):
        clicked = []

        def on_click(_):
            clicked.append(True)

        btn = Button(text="OK", x=10, y=10, width=40, height=20, on_click=on_click)

        self.assertTrue(btn.on_touch(_event(12, 12, TouchEvent.DOWN)))
        self.assertTrue(btn.on_touch(_event(12, 12, TouchEvent.UP)))
        self.assertEqual(len(clicked), 1)

    def test_virtual_keyboard_inserts_and_backspace(self):
        text = TextInput(x=0, y=0, width=120, height=24)
        kb = VirtualKeyboard(x=0, y=30, width=220, height=120, target=text)

        self.assertTrue(kb.on_touch(_event(1, 31, TouchEvent.DOWN)))
        self.assertTrue(kb.on_touch(_event(1, 31, TouchEvent.UP)))
        self.assertEqual(text.value, "Q")

        self.assertTrue(kb.on_touch(_event(90, 121, TouchEvent.DOWN)))
        self.assertTrue(kb.on_touch(_event(90, 121, TouchEvent.UP)))
        self.assertEqual(text.value, "")

    def test_buffered_canvas_draw_fallback_or_bitmap(self):
        display = FakeDisplay()
        canvas = BufferedCanvas(x=4, y=6, width=20, height=12, bg_color=0x0010)
        canvas.redraw()
        canvas.draw(display)

        names = [op[0] for op in display.ops]
        self.assertTrue("fill_rect" in names or "draw_bitmap" in names)

    def test_app_process_input_and_render_once(self):
        display = FakeDisplay()
        touch = FakeTouch([(12, 12), None])
        screen = Screen(name="smoke", background=0x0000, width=64, height=64)

        hit = []

        def on_click(_):
            hit.append(True)

        btn = Button(text="B", x=8, y=8, width=24, height=16, on_click=on_click)
        screen.add(btn)

        app = App(renderer=display, touch=touch, screen=screen, frame_delay_ms=1)

        self.assertTrue(app.render_once())
        self.assertTrue(app.process_input_once())
        self.assertTrue(app.process_input_once())
        self.assertFalse(app.process_input_once())

        app.render_once()
        self.assertEqual(len(hit), 1)

    def test_app_metrics_snapshot_and_reset(self):
        display = FakeDisplay()
        screen = Screen(name="metrics", background=0x0000, width=32, height=32)
        app = App(renderer=display, touch=FakeTouch([]), screen=screen, frame_delay_ms=1)

        app.render_once()
        app.process_input_once()

        snap = app.get_metrics_snapshot()
        self.assertGreaterEqual(snap["frames_total"], 1)
        self.assertGreaterEqual(snap["frames_rendered"], 1)
        self.assertIn("heap_free_bytes", snap)
        self.assertIn("heap_alloc_bytes", snap)
        self.assertIn("gc_collections_observed", snap)

        app.reset_metrics()
        snap2 = app.get_metrics_snapshot()
        self.assertEqual(snap2["frames_total"], 0)
        self.assertEqual(snap2["frames_rendered"], 0)

    def test_metrics_formatter_and_serial_hook(self):
        snapshot = {
            "avg_frame_ms": 5,
            "max_frame_ms": 8,
            "avg_touch_to_render_ms": 12,
            "max_touch_to_render_ms": 20,
            "touch_events_total": 7,
            "frames_rendered": 10,
            "frames_skipped": 2,
            "heap_free_bytes": 40960,
            "heap_alloc_bytes": 8192,
            "gc_collections_observed": 1,
        }

        line = format_metrics_line(snapshot, prefix="TEST")
        self.assertTrue(line.startswith("TEST "))
        self.assertIn("frame_avg=5", line)
        self.assertIn("lat_avg=12", line)
        self.assertIn("heap_free=40960", line)
        self.assertIn("gc_obs=1", line)

        lines = []
        hook = create_serial_metrics_hook(writer=lines.append, prefix="HOOK")
        hook(snapshot)
        self.assertEqual(len(lines), 1)
        self.assertTrue(lines[0].startswith("HOOK "))


if __name__ == "__main__":
    unittest.main()
