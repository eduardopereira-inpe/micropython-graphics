# micropython-graphics

micropython-graphics is a hardware-agnostic graphics engine layer for MicroPython.

The project is derived from the real CYDGUI graphics implementation and extracted as an independent library.

## Design Direction

Application
-> micropython-graphics
-> Display abstraction
-> Driver
-> Hardware

The engine never imports concrete hardware drivers.

## Package Structure

- src/graphics/core
- src/graphics/animation
- src/graphics/sprites
- src/graphics/backgrounds
- src/graphics/tilemap
- src/graphics/camera
- src/graphics/scene
- src/graphics/widgets
- src/graphics/assets

## Deliverables Included

- Diagnostic report: docs/diagnostico.md
- Class mapping table: docs/mapeamento.md
- Proposed architecture tree: docs/arquitetura_proposta.md
- Initial architecture and class skeletons under src/graphics
- Migration plan (below)

## Migration Plan (without modifying CYDGUI)

1. Keep CYDGUI untouched.
2. Import micropython-graphics in parallel from app code.
3. Replace direct imports from cydgui.graphics with graphics.* package imports in new projects.
4. Keep rendering through a Display-compatible abstraction:
   - clear(color)
   - draw_bitmap(x, y, bitmap, w, h)
5. Move optional app behaviors (touch/gameplay) outside engine package.

## MicroPython constraints

The code prioritizes:
- low allocation patterns
- lightweight classes with __slots__
- no heavy third-party dependencies
- explicit resource handling for file-backed sprite sheets

## MIP Installation

```python
import mip

mip.install("github:<usuario>/micropython-graphics")
```

## Examples

- Minimal engine loop: examples/basic_sprite_scene.py
- Complete hardware demo with micropython-ili9341-xpt2046: examples/ili9341_complete_graphics_demo.py
- Matrix Rain with the new ILI9341 stack: examples/matrix_rain_ili9341.py
- Touch-driven cat sprite with examples/assets sprite sheet: examples/cat_touch_ili9341.py

## License

MIT. See LICENSE.
