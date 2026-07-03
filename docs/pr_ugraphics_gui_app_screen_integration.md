# PR: UGraphics App/Screen Integration (Phase 5)

## Goal
Use the new GUI runtime (`App` + `Screen`) directly in the hardware widget demo while preserving the two-task execution model.

## Scope in this PR
- Add one-step public methods to `App`:
  - `process_input_once()`
  - `render_once()`
- Migrate `examples/basic_gui_widgets.py` to:
  - `BasicScreen(Screen)` as root widget tree
  - `App(renderer, touch, screen)` runtime wiring
  - Two tasks (`touch` and `render`) orchestrated by the example

## Why
- Keeps the runtime responsibilities in `ugraphics.gui`
- Keeps user-level control for split task scheduling on constrained targets
- Reduces custom loop logic duplicated in examples

## Notes
- `BasicScreen` now handles focus defocus and touch-driven canvas redraw.
- Buffered canvas and keyboard integration remain active.
