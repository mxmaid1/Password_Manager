import time


class InactivityLock:
    def __init__(self, timeout_seconds: int) -> None:
        self.timeout_seconds = timeout_seconds
        self._last_activity = time.time()

    def ping(self) -> None:
        self._last_activity = time.time()

    def is_expired(self) -> bool:
        return (time.time() - self._last_activity) >= self.timeout_seconds
