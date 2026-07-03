# ESP32 GUI Benchmark Checklist

## Objective
Provide a repeatable checklist to validate `ugraphics.gui` behavior on ESP32 + touch display targets.

## Baseline setup
1. Flash the same MicroPython firmware build for all runs.
2. Use the same display/touch wiring and SPI clock settings.
3. Disable unrelated network/background jobs during measurement.
4. Run at least 3 repetitions per scenario.

## Scenarios
1. Idle screen with no touch events for 30s.
2. Rapid tap test on button and keyboard for 30s.
3. Continuous drag over keyboard area for 30s.
4. Text entry burst: 50 key presses + 10 backspaces.
5. Screen with buffered canvas redraw on every touch up.

## Metrics to collect
1. Average frame time (ms).
2. Worst frame time (p95 and max).
3. Touch-to-visual latency (ms).
4. Free heap before/after each scenario.
5. Number of GC collections per scenario.
6. CPU saturation symptoms (stutter, dropped taps).

## Instrumentation hints
1. Use `time.ticks_ms()` for coarse timing buckets.
2. Sample `gc.mem_free()` and `gc.mem_alloc()` periodically.
3. Count redraw events per widget (`draw_count` style counters).
4. Log dropped touch events when queue is full.

## Acceptance thresholds (initial)
1. Idle average frame <= 20 ms.
2. Tap interaction visual response <= 80 ms.
3. No cumulative heap loss across 3 repetitions.
4. No hard lockups during continuous drag.
5. No repeated full-screen clears unless screen switch occurs.

## Regression policy
1. Treat >15% frame-time regression as a blocker.
2. Treat any new lockup as a blocker.
3. Require before/after benchmark notes in PR description for GUI runtime changes.
