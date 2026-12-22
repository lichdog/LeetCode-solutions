"""
For each element, count smaller elements to its right.
Approach: scan right to left over coordinate-compressed values with a Fenwick tree counting values already seen.
Time: O(n log n). Space: O(n).
"""
from typing import List


class Solution:
    def countSmaller(self, nums: List[int]) -> List[int]:
        ranks = {v: i + 1 for i, v in enumerate(sorted(set(nums)))}
        tree = [0] * (len(ranks) + 2)

        def add(i):
            while i < len(tree):
                tree[i] += 1
                i += i & -i

        def prefix(i):
            total = 0
            while i > 0:
                total += tree[i]
                i -= i & -i
            return total

        result = [0] * len(nums)
        for i in range(len(nums) - 1, -1, -1):
            rank = ranks[nums[i]]
            result[i] = prefix(rank - 1)
            add(rank)
        return result


if __name__ == "__main__":
    sol = Solution()
    assert sol.countSmaller([5, 2, 6, 1]) == [2, 1, 1, 0]
    assert sol.countSmaller([-1]) == [0]
    assert sol.countSmaller([-1, -1]) == [0, 0]
    print("OK")
