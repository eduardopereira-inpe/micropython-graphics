# micropython-ugraphics

micropython-ugraphics is a hardware-agnostic graphics engine layer for MicroPython.

The project is derived from the real CYDGUI graphics implementation and extracted as an independent library.

## Design Direction

Application
-> micropython-ugraphics
-> Display abstraction
-> Driver
-> Hardware

The engine never imports concrete hardware drivers.

## Package Structure

- src/ugraphics/core
- src/ugraphics/animation
- src/ugraphics/sprites
- src/ugraphics/backgrounds
- src/ugraphics/tilemap
- src/ugraphics/camera
- src/ugraphics/scene
- src/ugraphics/gui
- src/ugraphics/widgets
- src/ugraphics/assets

## Deliverables Included

- Diagnostic report: docs/diagnostico.md
- Class mapping table: docs/mapeamento.md
- Proposed architecture tree: docs/arquitetura_proposta.md
- Initial architecture and class skeletons under src/ugraphics
- Migration plan (below)

## Migration Plan (without modifying CYDGUI)

1. Keep CYDGUI untouched.
2. Import micropython-ugraphics in parallel from app code.
3. Replace direct imports from cydgui.graphics with `ugraphics.*` package imports in new projects.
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

## Minimal GUI Widgets

ugraphics includes a GUI runtime under `ugraphics.gui` and a small widget set under `ugraphics.gui.widgets`:
- `Label`
- `Button`
- `TextInput`
- `Canvas`

They are intentionally minimal and focused on embedded constraints.

Example imports:

```python
from ugraphics.gui import App, Screen
from ugraphics.gui.widgets import Label, Button, TextInput, Canvas
```

Runtime metrics are available in `App` through lightweight counters and snapshots:
- `get_metrics_snapshot()`
- `reset_metrics()`
- `maybe_emit_metrics()` via `metrics_hook`

## MIP Installation

```python
import mip

mip.install("github:<usuario>/micropython-ugraphics")
```

## Examples

- Minimal engine loop: examples/basic_sprite_scene.py
- Complete hardware demo with micropython-ili9341-xpt2046: examples/ili9341_complete_graphics_demo.py
- Matrix Rain with the new ILI9341 stack: examples/matrix_rain_ili9341.py
- Touch-driven cat sprite with examples/assets sprite sheet: examples/cat_touch_ili9341.py
- Minimal GUI widgets demo: examples/basic_gui_widgets.py

## License

MIT. See LICENSE.
