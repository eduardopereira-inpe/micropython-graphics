# PR: UGraphics Buffered Canvas (Phase 4)

## Goal
Add a canvas widget that keeps its own RGB565 buffer and flushes in a single block draw.

## Scope in this PR
- Add `BufferedCanvas` in `ugraphics.gui.widgets`
- Export `BufferedCanvas` from `ugraphics.gui.widgets` and `ugraphics.gui`
- Add MIP mapping for `buffered_canvas.py`
- Integrate `BufferedCanvas` in `examples/basic_gui_widgets.py`

## API
- `redraw()`: re-renders the internal buffer via callback and marks widget dirty
- `clear()`: clears internal buffer with background color and marks widget dirty
- `buffered`: indicates if framebuf-backed buffering is available

## Rendering behavior
- Buffered path (`framebuf` present):
  - draw into internal frame buffer
  - flush once with `display.draw_bitmap(...)`
- Fallback path (`framebuf` unavailable):
  - immediate draw to display, preserving compatibility

## Notes
- This PR keeps the two-task model in the example.
- Dirty redraw is preserved while reducing line-by-line paint overhead for canvas-like regions.
