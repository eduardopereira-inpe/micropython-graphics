# PR: UGraphics GUI Virtual Keyboard (Phase 3)

## Goal
Provide practical text entry for touch-only devices using the new GUI runtime.

## Scope in this PR
- Add `VirtualKeyboard` widget in `ugraphics.gui.widgets`
- Export keyboard from `ugraphics.gui.widgets` and `ugraphics.gui`
- Add MIP URL mapping for keyboard module
- Integrate keyboard into `examples/basic_gui_widgets.py`

## Behavior
- 4 rows layout: `QWERTYUIOP`, `ASDFGHJKL`, `ZXCVBNM`, `SPACE BS OK`
- Press/release semantics follow `TouchEvent` (`DOWN`/`MOVE`/`UP`)
- `SPACE` inserts a space
- `BS` performs backspace
- `OK` triggers submit callback

## Notes
- The example keeps the two-task architecture and dirty redraw strategy.
- Keyboard updates `TextInput` without introducing full-screen redraw.
