"""
Wrap an iterator so the next element can be peeked without consuming it.
Approach: keep one element of lookahead buffered; next() returns the buffer and refills it.
Time: O(1) per operation. Space: O(1).
"""


class Iterator:
    """Simple list-backed iterator with the LeetCode interface, for tests."""

    def __init__(self, nums):
        self._nums = list(nums)
        self._index = 0

    def hasNext(self):
        return self._index < len(self._nums)

    def next(self):
        value = self._nums[self._index]
        self._index += 1
        return value


class PeekingIterator:
    def __init__(self, iterator):
        if hasattr(iterator, "hasNext"):
            self._iterator = iterator
        else:  # accept a plain Python iterator too
            self._iterator = Iterator(list(iterator))
        self._has_buffered = self._iterator.hasNext()
        self._buffered = self._iterator.next() if self._has_buffered else None

    def peek(self):
        return self._buffered

    def next(self):
        value = self._buffered
        if self._iterator.hasNext():
            self._buffered = self._iterator.next()
            self._has_buffered = True
        else:
            self._buffered = None
            self._has_buffered = False
        return value

    def hasNext(self):
        return self._has_buffered


if __name__ == "__main__":
    it = PeekingIterator(Iterator([1, 2, 3]))
    assert it.next() == 1
    assert it.peek() == 2
    assert it.next() == 2
    assert it.next() == 3
    assert it.hasNext() is False
    print("OK")
