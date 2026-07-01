"""Matrix Rain demo using the new ili9341_xpt2046 display package.

This is a direct migration of the legacy CYDGUI-style effect to the new stack.
Adjust pin mapping for your board before running.
"""

from random import randint
from time import sleep_ms

from machine import Pin, SPI

from ili9341_xpt2046.display.display import Display, color565
from ili9341_xpt2046.display.drivers.ili9341 import ILI9341Driver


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


class MatrixRain:
    CELL = 8

    def __init__(self, display):
        self.display = display

        self.BLACK = 0
        self.WHITE = color565(255, 255, 255)

        self.GREEN1 = color565(0, 255, 0)
        self.GREEN2 = color565(0, 180, 0)
        self.GREEN3 = color565(0, 100, 0)

        self.cols = display.width // self.CELL
        self.drops = []

        for _ in range(self.cols):
            self.drops.append({"y": randint(-30, 0), "speed": randint(1, 2)})

    def random_char(self):
        return chr(randint(33, 126))

    def update(self):
        rows = self.display.height // self.CELL

        for col in range(self.cols):
            d = self.drops[col]

            if randint(0, 2):
                continue

            x = col * self.CELL
            y = d["y"]

            if 0 <= y < rows:
                self.display.draw_text(
                    x,
                    y * self.CELL,
                    self.random_char(),
                    self.WHITE,
                    self.BLACK,
                )

            colors = (self.GREEN1, self.GREEN2, self.GREEN3)
            for tail in range(1, 4):
                ty = y - tail
                if 0 <= ty < rows:
                    self.display.draw_text(
                        x,
                        ty * self.CELL,
                        self.random_char(),
                        colors[tail - 1],
                        self.BLACK,
                    )

            erase = y - 8
            if 0 <= erase < rows:
                self.display.fill_rect(
                    x,
                    erase * self.CELL,
                    self.CELL,
                    self.CELL,
                    self.BLACK,
                )

            d["y"] += d["speed"]

            if d["y"] > rows + 10:
                d["y"] = randint(-30, 0)
                d["speed"] = randint(1, 3)


def main():
    display = make_display()
    display.clear(0)

    matrix = MatrixRain(display)

    while True:
        matrix.update()
        sleep_ms(30)


main()
