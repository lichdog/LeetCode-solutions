"""
Summary: Fixed-capacity circular double-ended queue.
Approach: Ring buffer with head index and size; front operations move the
head backwards modulo capacity.
Time: O(1) per operation. Space: O(k).
"""


class MyCircularDeque:
    def __init__(self, k: int):
        self.buf = [0] * k
        self.capacity = k
        self.head = 0
        self.size = 0

    def insertFront(self, value: int) -> bool:
        if self.isFull():
            return False
        self.head = (self.head - 1) % self.capacity
        self.buf[self.head] = value
        self.size += 1
        return True

    def insertLast(self, value: int) -> bool:
        if self.isFull():
            return False
        self.buf[(self.head + self.size) % self.capacity] = value
        self.size += 1
        return True

    def deleteFront(self) -> bool:
        if self.isEmpty():
            return False
        self.head = (self.head + 1) % self.capacity
        self.size -= 1
        return True

    def deleteLast(self) -> bool:
        if self.isEmpty():
            return False
        self.size -= 1
        return True

    def getFront(self) -> int:
        return -1 if self.isEmpty() else self.buf[self.head]

    def getRear(self) -> int:
        if self.isEmpty():
            return -1
        return self.buf[(self.head + self.size - 1) % self.capacity]

    def isEmpty(self) -> bool:
        return self.size == 0

    def isFull(self) -> bool:
        return self.size == self.capacity


if __name__ == "__main__":
    d = MyCircularDeque(3)
    assert d.insertLast(1) is True
    assert d.insertLast(2) is True
    assert d.insertFront(3) is True
    assert d.insertFront(4) is False
    assert d.getRear() == 2
    assert d.isFull() is True
    assert d.deleteLast() is True
    assert d.insertFront(4) is True
    assert d.getFront() == 4
    print("OK")
