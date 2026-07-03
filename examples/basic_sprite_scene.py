"""Minimal scene loop example for micropython-ugraphics.

The display object is expected to expose:
- clear(color)
- draw_bitmap(x, y, bitmap, w, h)
"""

import time

from ugraphics.animation.animation import Animation
from ugraphics.backgrounds.solid import SolidBackground
from ugraphics.scene.scene import Scene
from ugraphics.scene.scene_manager import SceneManager
from ugraphics.sprites.sprite import Sprite
from ugraphics.sprites.spriteatlas import SpriteAtlas
from ugraphics.sprites.spritesheet import SpriteSheet


def ticks_ms():
    fn = getattr(time, "ticks_ms", None)
    if fn is not None:
        return fn()

    return int(time.time() * 1000)


def build_scene(sheet_path):
    sheet = SpriteSheet(
        path=sheet_path,
        frame_width=32,
        frame_height=32,
        sheet_width=192,
        sheet_height=96,
        cache_size=8,
    )

    atlas = SpriteAtlas()
    atlas.add(Animation.row(sheet, name="idle", row=0, count=4, fps=3))

    sprite = Sprite(sheet=sheet, atlas=atlas, x=20, y=20)
    sprite.play("idle")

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

    scene = Scene(name="main", background=SolidBackground(0x0000))
    layer = scene.add_layer()
    layer.add(SpriteNode(sprite))

    manager = SceneManager()
    manager.register(scene)
    manager.set_current("main")

    return manager


def run_loop(display, manager):
    while True:
        now = ticks_ms()
        manager.update(now)
        manager.draw(display)
