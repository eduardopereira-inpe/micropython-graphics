# PR: UGraphics GUI Widgets (Phase 2)

## Goal
Port practical minimal widgets onto the new `ugraphics.gui` runtime foundation.

## Scope in this PR
- Add `ugraphics.gui.widgets` namespace:
  - `Label`
  - `Button`
  - `TextInput`
  - `Canvas`
- Export widgets from `ugraphics.gui`
- Add MIP URL mappings for new widget modules
- Migrate `examples/basic_gui_widgets.py` imports/events to the new runtime widgets

## Notes
- The example keeps the two-task model (touch + render) and dirty widget redraw.
- Widget touch handling now uses `TouchEvent` (`DOWN`/`MOVE`/`UP`) from `ugraphics.gui`.

## Follow-ups
1. Add `VirtualKeyboard` in `ugraphics.gui.widgets`.
2. Add buffered canvas widget for large region updates.
3. Switch demo to full `App/Screen` runtime integration once keyboard flow is in place.
