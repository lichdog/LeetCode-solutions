"""
An iterator over the elements of a list of lists, in order,
skipping empty inner lists.
Approach: keep row/column pointers and advance past exhausted or
empty rows before each read.
Time: O(1) amortized per operation. Space: O(1) extra.
"""
from typing import List


class Vector2D:
    def __init__(self, vec: List[List[int]]):
        self._vec = vec
        self._row = 0
        self._col = 0

    def _advance(self) -> None:
        while (self._row < len(self._vec)
               and self._col >= len(self._vec[self._row])):
            self._row += 1
            self._col = 0

    def next(self) -> int:
        self._advance()
        value = self._vec[self._row][self._col]
        self._col += 1
        return value

    def hasNext(self) -> bool:
        self._advance()
        return self._row < len(self._vec)


if __name__ == "__main__":
    vec = Vector2D([[1, 2], [3], [4]])
    assert vec.next() == 1
    assert vec.next() == 2
    assert vec.next() == 3
    assert vec.hasNext() is True
    assert vec.next() == 4
    assert vec.hasNext() is False
    print("OK")
