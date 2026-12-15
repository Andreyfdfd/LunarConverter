from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path
from threading import Lock, Event
from uuid import uuid4
from lunar_converter.core.routing import convert

@dataclass
class Job:
    source: Path
    destination: Path
    id: str = field(default_factory=lambda: uuid4().hex)
    status: str = "pending"
    error: str | None = None

class Scheduler:
    """Bounded worker pool; cancellation applies to pending jobs only."""
    def __init__(self, workers: int = 2):
        if not 1 <= workers <= 8:
            raise ValueError("workers must be between 1 and 8")
        self._pool = ThreadPoolExecutor(max_workers=workers)
        self._lock = Lock()
        self._jobs = {}
        self._closed = False

    def submit(self, source: Path, destination: Path) -> str:
        job = Job(Path(source), Path(destination))
        with self._lock:
            if self._closed:
                raise RuntimeError("Scheduler closed")
            self._jobs[job.id] = job
            self._pool.submit(self._run, job)
        return job.id

    def _run(self, job):
        with self._lock:
            if job.status == "cancelled":
                return
            job.status = "running"
        try:
            convert(job.source, job.destination)
        except Exception as exc:
            with self._lock:
                job.error = str(exc)
                job.status = "failed"
        else:
            with self._lock:
                job.status = "completed"

    def cancel(self, job_id: str) -> bool:
        with self._lock:
            job = self._jobs[job_id]
            if job.status != "pending":
                return False
            job.status = "cancelled"
            return True

    def snapshot(self):
        with self._lock:
            return [{"id": j.id, "source": str(j.source),
                     "destination": str(j.destination), "status": j.status,
                     "error": j.error} for j in self._jobs.values()]

    def close(self):
        with self._lock:
            self._closed = True
        self._pool.shutdown(wait=True)

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()
