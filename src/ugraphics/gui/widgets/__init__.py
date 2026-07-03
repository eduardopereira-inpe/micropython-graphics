"""Basic widgets built on top of ugraphics.gui runtime."""

from ugraphics.gui.widgets.label import Label
from ugraphics.gui.widgets.button import Button
from ugraphics.gui.widgets.text_input import TextInput
from ugraphics.gui.widgets.canvas import Canvas
from ugraphics.gui.widgets.virtual_keyboard import VirtualKeyboard
from ugraphics.gui.widgets.buffered_canvas import BufferedCanvas

__all__ = ["Label", "Button", "TextInput", "Canvas", "VirtualKeyboard", "BufferedCanvas"]
