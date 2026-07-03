# PR: GUI Quality and Benchmark Baseline (Phase 6)

## Goal
Raise confidence in `ugraphics.gui` runtime behavior with smoke tests and a hardware benchmark checklist.

## Scope in this PR
- Add smoke tests for:
  - touch event dispatch sequence
  - button press/release callback
  - virtual keyboard insert/backspace
  - buffered canvas draw path
  - app one-step input/render flow
- Add ESP32 GUI benchmark checklist for repeatable hardware validation.

## Files
- `tests/test_gui_smoke.py`
- `docs/esp32_gui_benchmark_checklist.md`

## Notes
- Tests run on CPython using small fake touch/display doubles.
- Hardware-specific behavior remains validated through checklist scenarios on-device.
