# PR: GUI Heap and GC Metrics (Phase 9)

## Goal
Extend GUI runtime metrics to include heap and GC observability for ESP32 benchmark runs.

## Scope in this PR
- Add optional memory sampling in `App` metrics snapshot:
  - `heap_free_bytes`
  - `heap_alloc_bytes`
  - `heap_free_min_bytes`
  - `heap_alloc_max_bytes`
  - `gc_collections_observed`
  - `gc_enabled`
- Extend serial formatter output with heap and GC fields.
- Update example HUD stats to show free heap summary.
- Extend smoke tests to cover new metrics fields.

## Notes
- Memory metrics are best-effort and runtime-dependent.
- On environments without MicroPython heap APIs, fields may remain `-1`.
- GC collection observation uses `gc.get_count()` pattern when available.
