"""Color helpers used by micropython-ugraphics."""


def color565(r, g, b):
    """Convert RGB888 values to RGB565."""
    return ((r & 0xF8) << 8) | ((g & 0xFC) << 3) | (b >> 3)
