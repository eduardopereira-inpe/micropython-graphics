# PR: GUI Serial Metrics Export (Phase 8)

## Goal
Provide an official, reusable serial export path for `App` runtime metrics.

## Scope in this PR
- Add `ugraphics.gui.metrics` with:
  - `format_metrics_line(snapshot, prefix="UGFX")`
  - `create_serial_metrics_hook(writer=None, prefix="UGFX")`
- Export metrics helpers from `ugraphics.gui`
- Add MIP mapping for `ugraphics/gui/metrics.py`
- Integrate serial metrics output in `examples/basic_gui_widgets.py`
- Add smoke coverage for formatter and hook

## Output format
Single-line key/value output suitable for serial logs:
`UGFX frame_avg=... frame_max=... lat_avg=... lat_max=... touch=... rendered=... skipped=...`

## Notes
- Example uses a combined metrics hook: updates on-screen stats and logs to serial.
- The helper accepts custom writer callable for tests or redirected logging.
