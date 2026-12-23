"""
Summary: Pick an index with probability proportional to its weight.
Approach: Build prefix sums; draw a uniform target in the total range and
binary-search the first prefix exceeding it.
Time: O(n) build, O(log n) per pick. Space: O(n).
"""
import bisect
import random
from typing import List


class Solution:
    def __init__(self, w: List[int]):
        self.prefix = []
        total = 0
        for x in w:
            total += x
            self.prefix.append(total)
        self.total = total

    def pickIndex(self) -> int:
        return bisect.bisect_right(self.prefix, random.randrange(self.total))


if __name__ == "__main__":
    random.seed(0)
    assert Solution([1]).pickIndex() == 0
    sol = Solution([1, 3])
    assert all(sol.pickIndex() in (0, 1) for _ in range(20))
    print("OK")
