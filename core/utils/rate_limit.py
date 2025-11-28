import time
from typing import Dict


class SimpleRateLimiter:
    def __init__(self, calls: int, per_seconds: float) -> None:
        self.calls = calls
        self.per = per_seconds
        self.events: Dict[str, list[float]] = {}

    def allow(self, key: str) -> bool:
        now = time.time()
        window_start = now - self.per
        events = [t for t in self.events.get(key, []) if t >= window_start]
        if len(events) >= self.calls:
            self.events[key] = events
            return False
        events.append(now)
        self.events[key] = events
        return True
