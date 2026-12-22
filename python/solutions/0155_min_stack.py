"""
Stack supporting push, pop, top, and retrieving the current minimum,
all in constant time.
Approach: store (value, minimum-so-far) pairs; the top pair's second
element is the stack minimum.
Time: O(1) per operation. Space: O(n).
"""


class MinStack:
    def __init__(self):
        self._stack = []

    def push(self, val: int) -> None:
        current_min = val if not self._stack else min(val, self._stack[-1][1])
        self._stack.append((val, current_min))

    def pop(self) -> None:
        self._stack.pop()

    def top(self) -> int:
        return self._stack[-1][0]

    def getMin(self) -> int:
        return self._stack[-1][1]


if __name__ == "__main__":
    stack = MinStack()
    stack.push(-2)
    stack.push(0)
    stack.push(-3)
    assert stack.getMin() == -3
    stack.pop()
    assert stack.top() == 0
    assert stack.getMin() == -2
    print("OK")
