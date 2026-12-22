"""
Range-sum queries over an array whose values can be updated.
Approach: Fenwick tree; point updates and prefix sums both climb by lowbit steps.
Time: O(log n) per update/query. Space: O(n).
"""
from typing import List


class NumArray:
    def __init__(self, nums: List[int]):
        self.nums = list(nums)
        self.tree = [0] * (len(nums) + 1)
        for i, x in enumerate(nums):
            self._add(i, x)

    def _add(self, index, delta):
        i = index + 1
        while i < len(self.tree):
            self.tree[i] += delta
            i += i & -i

    def _prefix(self, index):
        total = 0
        i = index + 1
        while i > 0:
            total += self.tree[i]
            i -= i & -i
        return total

    def update(self, index: int, val: int) -> None:
        self._add(index, val - self.nums[index])
        self.nums[index] = val

    def sumRange(self, left: int, right: int) -> int:
        return self._prefix(right) - (self._prefix(left - 1) if left else 0)


if __name__ == "__main__":
    num_array = NumArray([1, 3, 5])
    assert num_array.sumRange(0, 2) == 9
    num_array.update(1, 2)
    assert num_array.sumRange(0, 2) == 8
    print("OK")
