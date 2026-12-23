"""
Summary: Repeatedly return a uniformly random still-zero cell of an m-by-n
matrix and mark it one; reset clears all marks.
Approach: Virtual Fisher-Yates shuffle over flattened indices: keep a map of
swapped positions and a shrinking pool size, so each flip is O(1).
Time: O(1) per flip/reset. Space: O(number of flips).
"""
import random
from typing import List


class Solution:
    def __init__(self, m: int, n: int):
        self.m, self.n = m, n
        self.reset()

    def flip(self) -> List[int]:
        pick = random.randrange(self.remaining)
        self.remaining -= 1
        chosen = self.swapped.get(pick, pick)
        self.swapped[pick] = self.swapped.get(self.remaining, self.remaining)
        return [chosen // self.n, chosen % self.n]

    def reset(self) -> None:
        self.remaining = self.m * self.n
        self.swapped = {}


if __name__ == "__main__":
    random.seed(0)
    sol = Solution(3, 1)
    seen = {tuple(sol.flip()) for _ in range(3)}
    assert seen == {(0, 0), (1, 0), (2, 0)}
    sol.reset()
    assert tuple(sol.flip()) in seen
    print("OK")
