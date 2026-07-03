"""Helpers for exporting App runtime metrics."""


def format_metrics_line(snapshot, prefix="UGFX"):
    frame_avg = int(snapshot.get("avg_frame_ms", 0))
    frame_max = int(snapshot.get("max_frame_ms", 0))
    latency_avg = int(snapshot.get("avg_touch_to_render_ms", 0))
    latency_max = int(snapshot.get("max_touch_to_render_ms", 0))
    touch = int(snapshot.get("touch_events_total", 0))
    rendered = int(snapshot.get("frames_rendered", 0))
    skipped = int(snapshot.get("frames_skipped", 0))
    heap_free = int(snapshot.get("heap_free_bytes", -1))
    heap_alloc = int(snapshot.get("heap_alloc_bytes", -1))
    gc_obs = int(snapshot.get("gc_collections_observed", 0))

    return (
        "{p} frame_avg={fa} frame_max={fm} "
        "lat_avg={la} lat_max={lm} touch={t} rendered={r} skipped={s} "
        "heap_free={hf} heap_alloc={ha} gc_obs={gc}".format(
            p=str(prefix),
            fa=frame_avg,
            fm=frame_max,
            la=latency_avg,
            lm=latency_max,
            t=touch,
            r=rendered,
            s=skipped,
            hf=heap_free,
            ha=heap_alloc,
            gc=gc_obs,
        )
    )


def create_serial_metrics_hook(writer=None, prefix="UGFX"):
    if writer is None:
        writer = print

    def _hook(snapshot):
        writer(format_metrics_line(snapshot, prefix=prefix))

    return _hook
