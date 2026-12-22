"""
Average of the most recent values in a stream, up to a fixed window size.
Approach: keep the window in a deque with a running sum, evicting the oldest value when the window is full.
Time: O(1) per next. Space: O(size).
"""
from collections import deque


class MovingAverage:
    def __init__(self, size: int):
        self.size = size
        self.window = deque()
        self.total = 0

    def next(self, val: int) -> float:
        self.window.append(val)
        self.total += val
        if len(self.window) > self.size:
            self.total -= self.window.popleft()
        return self.total / len(self.window)


if __name__ == "__main__":
    avg = MovingAverage(3)
    assert avg.next(1) == 1.0
    assert avg.next(10) == 5.5
    assert abs(avg.next(3) - 14 / 3) < 1e-9
    assert avg.next(5) == 6.0
    print("OK")
