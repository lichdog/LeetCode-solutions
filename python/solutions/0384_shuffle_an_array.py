"""
Shuffle an array uniformly at random, and reset it to the original order.
Approach: keep a pristine copy; shuffle a fresh copy with Fisher-Yates swaps.
Time: O(n) per shuffle/reset. Space: O(n).
"""
import random
from typing import List


class Solution:
    def __init__(self, nums: List[int]):
        self.original = list(nums)

    def reset(self) -> List[int]:
        return list(self.original)

    def shuffle(self) -> List[int]:
        arr = list(self.original)
        for i in range(len(arr) - 1, 0, -1):
            j = random.randrange(i + 1)
            arr[i], arr[j] = arr[j], arr[i]
        return arr


if __name__ == "__main__":
    sol = Solution([1, 2, 3])
    assert sorted(sol.shuffle()) == [1, 2, 3]
    assert sol.reset() == [1, 2, 3]
    assert sorted(sol.shuffle()) == [1, 2, 3]
    print("OK")
