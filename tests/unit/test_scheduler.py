from lunar_converter.core.scheduler import Scheduler

def test_batch(tmp_path):
    with Scheduler(2) as queue:
        for i in range(5):
            source = tmp_path / f"{i}.txt"
            source.write_text("hello", encoding="utf-8")
            queue.submit(source, source.with_suffix(".md"))
    assert all(j["status"] == "completed" for j in queue.snapshot())
    assert len(queue.snapshot()) == 5

def test_failure(tmp_path):
    with Scheduler(1) as queue:
        queue.submit(tmp_path / "missing.txt", tmp_path / "out.md")
    assert queue.snapshot()[0]["status"] == "failed"
    assert queue.snapshot()[0]["error"]

def test_pending_cancel(tmp_path, monkeypatch):
    from threading import Event
    import lunar_converter.core.scheduler as module
    started, release = Event(), Event()
    def blocked(*args):
        started.set()
        release.wait(5)
    monkeypatch.setattr(module, "convert", blocked)
    with Scheduler(1) as queue:
        queue.submit(tmp_path / "a.txt", tmp_path / "a.md")
        try:
            assert started.wait(3)
            second = queue.submit(tmp_path / "b.txt", tmp_path / "b.md")
            assert queue.cancel(second)
        finally:
            release.set()
    assert queue.snapshot()[1]["status"] == "cancelled"
