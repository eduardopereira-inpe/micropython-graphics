"""RGB565 loading helpers."""


def load_rgb565(path, width, height):
    size = int(width) * int(height) * 2
    with open(path, "rb") as file:
        return file.read(size)
