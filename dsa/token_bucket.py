class TokenBucket:
    def __init__(self, capacity: float, refill_per_sec: float) -> None:
        self.capacity = capacity
        self.refill_per_sec = refill_per_sec
        self.tokens = capacity

    def refill(self, elapsed_sec: float) -> None:
        if elapsed_sec > 0:
            self.tokens = min(self.capacity, self.tokens + elapsed_sec * self.refill_per_sec)

    def allow(self, cost: float = 1.0) -> bool:
        if cost <= self.tokens:
            self.tokens -= cost
            return True
        return False
