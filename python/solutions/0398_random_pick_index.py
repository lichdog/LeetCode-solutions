"""
Return a uniformly random index at which a target value occurs.
Approach: group indices by value once, then pick uniformly from the group.
Time: O(n) setup, O(1) per pick. Space: O(n).
"""
import random
from collections import defaultdict
from typing import List


class Solution:
    def __init__(self, nums: List[int]):
        self.indices = defaultdict(list)
        for i, x in enumerate(nums):
            self.indices[x].append(i)

    def pick(self, target: int) -> int:
        return random.choice(self.indices[target])


if __name__ == "__main__":
    sol = Solution([1, 2, 3, 3, 3])
    assert all(sol.pick(3) in (2, 3, 4) for _ in range(50))
    assert sol.pick(1) == 0
    print("OK")
