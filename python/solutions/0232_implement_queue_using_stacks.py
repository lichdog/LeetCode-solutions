"""
A FIFO queue built on top of two LIFO stacks.
Approach: push onto the inbox stack; when the outbox is empty,
pour the inbox into it, reversing the order for pop and peek.
Time: amortized O(1) per operation. Space: O(n).
"""


class MyQueue:
    def __init__(self):
        self._inbox = []
        self._outbox = []

    def push(self, x: int) -> None:
        self._inbox.append(x)

    def _shift(self) -> None:
        if not self._outbox:
            while self._inbox:
                self._outbox.append(self._inbox.pop())

    def pop(self) -> int:
        self._shift()
        return self._outbox.pop()

    def peek(self) -> int:
        self._shift()
        return self._outbox[-1]

    def empty(self) -> bool:
        return not self._inbox and not self._outbox


if __name__ == "__main__":
    queue = MyQueue()
    queue.push(1)
    queue.push(2)
    assert queue.peek() == 1
    assert queue.pop() == 1
    assert queue.empty() is False
    print("OK")
