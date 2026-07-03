# PR: UGraphics GUI Foundation

## Goal
Bring the proven CYDGUI runtime concepts into ugraphics while keeping the package minimal for ESP32.

## Scope in this PR
- Introduce a new optional namespace: `ugraphics.gui`
- Add tested runtime primitives adapted from CYDGUI:
  - `App` (async app loop)
  - `EventDispatcher` (touch down/move/up stream)
  - `TouchEvent` (reusable event object)
  - `Widget` (dirty propagation)
  - `Container` (child tree + dirty child redraw)
  - `Screen` (full-clear only when needed + partial redraw afterward)

## Why this structure
- Keeps `ugraphics` core focused on sprites/graphics.
- Provides a GUI runtime path without forcing heavy abstractions on projects that do not need GUI.
- Reuses architecture already validated in CYDGUI.

## Design principles
- Dirty redraw first, no full-screen redraw on every frame.
- Reuse objects and avoid unnecessary allocations.
- Async loop with tiny frame delay and optional task management.
- Hardware-agnostic API expectations: `renderer.clear(...)`, widget `draw(renderer)`, optional `renderer.flush()`.

## Next PRs
1. Port stable CYDGUI widgets to `ugraphics.gui.widgets`:
   - Label
   - Button
   - TextInput
   - VirtualKeyboard
2. Add buffered canvas variant with explicit flush semantics.
3. Integrate and benchmark with `ili9341_xpt2046` example app.
4. Add memory/performance checklist for ESP32 targets.
