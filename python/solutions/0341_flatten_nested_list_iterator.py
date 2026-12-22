"""
Iterator that yields the integers inside a nested list in order.
Approach: keep a stack of pending items; before each read, expand list items on top until an integer surfaces.
Time: O(1) amortized per next/hasNext. Space: O(depth + width).
"""
from typing import List


class NestedInteger:
    def __init__(self, value=None):
        if isinstance(value, list):
            self._list = value
            self._int = None
        else:
            self._list = None
            self._int = value

    def isInteger(self) -> bool:
        return self._list is None

    def getInteger(self) -> int:
        return self._int

    def getList(self) -> List["NestedInteger"]:
        return self._list


class NestedIterator:
    def __init__(self, nestedList: List[NestedInteger]):
        self.stack = list(reversed(nestedList))

    def next(self) -> int:
        self.hasNext()
        return self.stack.pop().getInteger()

    def hasNext(self) -> bool:
        while self.stack and not self.stack[-1].isInteger():
            self.stack.extend(reversed(self.stack.pop().getList()))
        return bool(self.stack)


if __name__ == "__main__":
    def nest(data):
        if isinstance(data, list):
            return NestedInteger([nest(x) for x in data])
        return NestedInteger(data)

    def drain(data):
        it = NestedIterator([nest(x) for x in data])
        out = []
        while it.hasNext():
            out.append(it.next())
        return out

    assert drain([[1, 1], 2, [1, 1]]) == [1, 1, 2, 1, 1]
    assert drain([1, [4, [6]]]) == [1, 4, 6]
    print("OK")
