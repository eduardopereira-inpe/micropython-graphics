"""Minimal GUI foundation for ugraphics."""

from ugraphics.gui.touch_event import TouchEvent
from ugraphics.gui.events import EventDispatcher
from ugraphics.gui.widget import Widget
from ugraphics.gui.container import Container
from ugraphics.gui.screen import Screen
from ugraphics.gui.app import App
from ugraphics.gui.widgets.label import Label
from ugraphics.gui.widgets.button import Button
from ugraphics.gui.widgets.text_input import TextInput
from ugraphics.gui.widgets.canvas import Canvas
from ugraphics.gui.widgets.virtual_keyboard import VirtualKeyboard
from ugraphics.gui.widgets.buffered_canvas import BufferedCanvas
from ugraphics.gui.metrics import format_metrics_line
from ugraphics.gui.metrics import create_serial_metrics_hook

__all__ = [
    "TouchEvent",
    "EventDispatcher",
    "Widget",
    "Container",
    "Screen",
    "App",
    "Label",
    "Button",
    "TextInput",
    "Canvas",
    "VirtualKeyboard",
    "BufferedCanvas",
    "format_metrics_line",
    "create_serial_metrics_hook",
]
