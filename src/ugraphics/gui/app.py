"""Minimal async GUI application loop for ugraphics."""

try:
    import uasyncio as asyncio
except Exception:
    import asyncio

try:
    import time
except Exception:
    time = None

try:
    import gc
except Exception:
    gc = None

from ugraphics.gui.events import EventDispatcher


class App:
    __slots__ = (
        "_renderer",
        "_touch",
        "_dispatcher",
        "_frame_delay_ms",
        "_screen",
        "_running",
        "_tasks",
        "_task_cleanup_counter",
        "_ticks_ms",
        "_ticks_diff",
        "_metrics_enabled",
        "_metrics_hook",
        "_metrics_interval_ms",
        "_last_metrics_emit_ms",
        "_frames_total",
        "_frames_rendered",
        "_frames_skipped",
        "_touch_events_total",
        "_frame_time_total_ms",
        "_frame_time_max_ms",
        "_touch_to_render_total_ms",
        "_touch_to_render_max_ms",
        "_touch_to_render_samples",
        "_pending_touch_ms",
        "_memory_metrics_enabled",
        "_heap_free_bytes",
        "_heap_alloc_bytes",
        "_heap_free_min_bytes",
        "_heap_alloc_max_bytes",
        "_gc_collections_observed",
        "_gc_enabled",
        "_last_gc_counter",
    )

    def __init__(
        self,
        renderer,
        touch=None,
        screen=None,
        frame_delay_ms=5,
        metrics_enabled=True,
        metrics_interval_ms=1000,
        metrics_hook=None,
        memory_metrics_enabled=True,
    ):
        self._renderer = renderer
        self._touch = touch
        self._dispatcher = EventDispatcher(touch)
        self._frame_delay_ms = int(frame_delay_ms)
        self._screen = None
        self._running = False
        self._tasks = set()
        self._task_cleanup_counter = 0

        ticks_ms_fn = getattr(time, "ticks_ms", None) if time is not None else None
        ticks_diff_fn = getattr(time, "ticks_diff", None) if time is not None else None

        if ticks_ms_fn is not None:
            self._ticks_ms = ticks_ms_fn
        else:
            mono = getattr(time, "monotonic", None) if time is not None else None
            if mono is not None:
                self._ticks_ms = lambda: int(mono() * 1000)
            else:
                self._ticks_ms = lambda: 0

        if ticks_diff_fn is not None:
            self._ticks_diff = ticks_diff_fn
        else:
            self._ticks_diff = lambda now, start: int(now) - int(start)

        self._metrics_enabled = bool(metrics_enabled)
        self._metrics_hook = metrics_hook
        self._metrics_interval_ms = int(metrics_interval_ms)
        self._last_metrics_emit_ms = self._ticks_ms()
        self._memory_metrics_enabled = bool(memory_metrics_enabled)

        self._frames_total = 0
        self._frames_rendered = 0
        self._frames_skipped = 0
        self._touch_events_total = 0
        self._frame_time_total_ms = 0
        self._frame_time_max_ms = 0
        self._touch_to_render_total_ms = 0
        self._touch_to_render_max_ms = 0
        self._touch_to_render_samples = 0
        self._pending_touch_ms = None

        self._heap_free_bytes = -1
        self._heap_alloc_bytes = -1
        self._heap_free_min_bytes = -1
        self._heap_alloc_max_bytes = -1
        self._gc_collections_observed = 0
        self._gc_enabled = True
        self._last_gc_counter = None

        self._sample_memory_metrics()

        if screen is not None:
            self.set_screen(screen)

    @property
    def screen(self):
        return self._screen

    def set_screen(self, screen):
        if self._screen is not None:
            self._screen.on_leave()

        self._screen = screen
        if self._screen is not None:
            self._screen.on_enter()

    def create_task(self, coro):
        task = asyncio.create_task(coro)
        self._tasks.add(task)
        return task

    def _cleanup_tasks(self):
        if not self._tasks:
            return

        for task in tuple(self._tasks):
            if task.done():
                self._tasks.discard(task)

    def _poll_touch(self):
        return self._dispatcher.poll()

    def process_input_once(self):
        screen = self._screen
        if screen is None:
            return False

        event = self._poll_touch()
        if event is None:
            return False

        if self._metrics_enabled:
            self._touch_events_total += 1
            self._pending_touch_ms = self._ticks_ms()

        screen.dispatch_touch(event)
        return True

    def _render(self):
        if self._metrics_enabled:
            self._frames_total += 1

        screen = self._screen
        if screen is None:
            if self._metrics_enabled:
                self._frames_skipped += 1
            return False

        if not screen.dirty:
            if self._metrics_enabled:
                self._frames_skipped += 1
            return False

        start_ms = self._ticks_ms() if self._metrics_enabled else 0
        screen.draw(self._renderer)
        if hasattr(self._renderer, "flush"):
            self._renderer.flush()

        if self._metrics_enabled:
            end_ms = self._ticks_ms()
            elapsed = self._ticks_diff(end_ms, start_ms)
            if elapsed < 0:
                elapsed = 0
            self._frames_rendered += 1
            self._frame_time_total_ms += elapsed
            if elapsed > self._frame_time_max_ms:
                self._frame_time_max_ms = elapsed

            pending_touch = self._pending_touch_ms
            if pending_touch is not None:
                latency = self._ticks_diff(end_ms, pending_touch)
                if latency < 0:
                    latency = 0
                self._touch_to_render_samples += 1
                self._touch_to_render_total_ms += latency
                if latency > self._touch_to_render_max_ms:
                    self._touch_to_render_max_ms = latency
                self._pending_touch_ms = None

        return True

    def render_once(self):
        return self._render()

    def _gc_counter_value(self):
        if gc is None:
            return None

        get_count = getattr(gc, "get_count", None)
        if get_count is None:
            return None

        value = get_count()
        if isinstance(value, tuple):
            total = 0
            for item in value:
                total += int(item)
            return total
        return int(value)

    def _sample_memory_metrics(self):
        if not self._memory_metrics_enabled:
            return

        if gc is None:
            self._gc_enabled = False
            return

        isenabled = getattr(gc, "isenabled", None)
        if isenabled is not None:
            try:
                self._gc_enabled = bool(isenabled())
            except Exception:
                self._gc_enabled = True

        mem_free_fn = getattr(gc, "mem_free", None)
        mem_alloc_fn = getattr(gc, "mem_alloc", None)

        free_value = None
        alloc_value = None

        if mem_free_fn is not None:
            try:
                free_value = int(mem_free_fn())
            except Exception:
                free_value = None

        if mem_alloc_fn is not None:
            try:
                alloc_value = int(mem_alloc_fn())
            except Exception:
                alloc_value = None

        if free_value is not None:
            self._heap_free_bytes = free_value
            if self._heap_free_min_bytes < 0 or free_value < self._heap_free_min_bytes:
                self._heap_free_min_bytes = free_value

        if alloc_value is not None:
            self._heap_alloc_bytes = alloc_value
            if alloc_value > self._heap_alloc_max_bytes:
                self._heap_alloc_max_bytes = alloc_value

        counter = self._gc_counter_value()
        if counter is not None:
            last = self._last_gc_counter
            if last is not None and counter < last:
                self._gc_collections_observed += 1
            self._last_gc_counter = counter

    def get_metrics_snapshot(self):
        self._sample_memory_metrics()

        rendered = self._frames_rendered
        latency_samples = self._touch_to_render_samples

        avg_frame = (self._frame_time_total_ms / rendered) if rendered else 0
        avg_touch_latency = (
            self._touch_to_render_total_ms / latency_samples if latency_samples else 0
        )

        return {
            "frames_total": self._frames_total,
            "frames_rendered": self._frames_rendered,
            "frames_skipped": self._frames_skipped,
            "touch_events_total": self._touch_events_total,
            "avg_frame_ms": avg_frame,
            "max_frame_ms": self._frame_time_max_ms,
            "avg_touch_to_render_ms": avg_touch_latency,
            "max_touch_to_render_ms": self._touch_to_render_max_ms,
            "touch_to_render_samples": self._touch_to_render_samples,
            "heap_free_bytes": self._heap_free_bytes,
            "heap_alloc_bytes": self._heap_alloc_bytes,
            "heap_free_min_bytes": self._heap_free_min_bytes,
            "heap_alloc_max_bytes": self._heap_alloc_max_bytes,
            "gc_collections_observed": self._gc_collections_observed,
            "gc_enabled": self._gc_enabled,
        }

    def reset_metrics(self):
        self._frames_total = 0
        self._frames_rendered = 0
        self._frames_skipped = 0
        self._touch_events_total = 0
        self._frame_time_total_ms = 0
        self._frame_time_max_ms = 0
        self._touch_to_render_total_ms = 0
        self._touch_to_render_max_ms = 0
        self._touch_to_render_samples = 0
        self._pending_touch_ms = None
        self._heap_free_bytes = -1
        self._heap_alloc_bytes = -1
        self._heap_free_min_bytes = -1
        self._heap_alloc_max_bytes = -1
        self._gc_collections_observed = 0
        self._last_gc_counter = None
        self._last_metrics_emit_ms = self._ticks_ms()
        self._sample_memory_metrics()

    def maybe_emit_metrics(self):
        if not self._metrics_enabled:
            return False

        hook = self._metrics_hook
        interval = self._metrics_interval_ms
        if hook is None or interval <= 0:
            return False

        now_ms = self._ticks_ms()
        elapsed = self._ticks_diff(now_ms, self._last_metrics_emit_ms)
        if elapsed < interval:
            return False

        self._last_metrics_emit_ms = now_ms
        hook(self.get_metrics_snapshot())
        return True

    async def _run_async(self):
        self._running = True

        while self._running:
            self.process_input_once()
            self._render()
            self.maybe_emit_metrics()

            self._task_cleanup_counter += 1
            if self._task_cleanup_counter >= 32:
                self._task_cleanup_counter = 0
                self._cleanup_tasks()

            sleep_ms = getattr(asyncio, "sleep_ms", None)
            if sleep_ms is not None:
                await sleep_ms(self._frame_delay_ms)
            else:
                await asyncio.sleep(self._frame_delay_ms / 1000)

    def stop(self):
        self._running = False
        self._cleanup_tasks()

    def run(self):
        asyncio.run(self._run_async())
