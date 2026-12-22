"""
A LIFO stack built on top of a single FIFO queue.
Approach: after each push, rotate the queue so the newest element
sits at the front, making pop and top plain queue operations.
Time: O(n) push, O(1) pop/top/empty. Space: O(n).
"""
from collections import deque


class MyStack:
    def __init__(self):
        self._queue = deque()

    def push(self, x: int) -> None:
        self._queue.append(x)
        for _ in range(len(self._queue) - 1):
            self._queue.append(self._queue.popleft())

    def pop(self) -> int:
        return self._queue.popleft()

    def top(self) -> int:
        return self._queue[0]

    def empty(self) -> bool:
        return not self._queue


if __name__ == "__main__":
    stack = MyStack()
    stack.push(1)
    stack.push(2)
    assert stack.top() == 2
    assert stack.pop() == 2
    assert stack.empty() is False
    print("OK")
