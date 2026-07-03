# PR: GUI Runtime Metrics Instrumentation (Phase 7)

## Goal
Add low-overhead runtime instrumentation to `ugraphics.gui.App` and surface metrics in the example UI.

## Scope in this PR
- Extend `App` with metrics counters and timing aggregates:
  - frame totals/rendered/skipped
  - average/max frame time
  - touch events total
  - average/max touch-to-render latency
- Add public APIs:
  - `get_metrics_snapshot()`
  - `reset_metrics()`
  - `maybe_emit_metrics()`
- Add optional constructor arguments:
  - `metrics_enabled`
  - `metrics_interval_ms`
  - `metrics_hook`
- Update `examples/basic_gui_widgets.py` to display runtime stats in a label.
- Add smoke test for metrics snapshot and reset.

## Notes
- Metrics are computed with `time.ticks_ms/ticks_diff` when available.
- On CPython fallback, monotonic milliseconds are used.
- Default behavior keeps compatibility with existing code paths.
