"""
Iterate a run-length encoded sequence, consuming n elements per query
and returning the last consumed value or -1.
Approach: keep an index and remaining count for the current run.
Time: O(1) amortised per element consumed. Space: O(n).
"""
from typing import List


class RLEIterator:
    def __init__(self, encoding: List[int]):
        self.enc = encoding
        self.i = 0

    def next(self, n: int) -> int:
        while self.i < len(self.enc):
            if n <= self.enc[self.i]:
                self.enc[self.i] -= n
                return self.enc[self.i+1]
            n -= self.enc[self.i]
            self.i += 2
        return -1


if __name__ == "__main__":
    it = RLEIterator([3,8,0,9,2,5])
    assert [it.next(2), it.next(1), it.next(1), it.next(2)] == \
        [8, 8, 5, -1]
    print("OK")
