"""
Repeatedly remove two numbers that add up to k; maximise how many such
pairs can be taken.
Approach: count values, then for each value x pair it with k - x;
complementary values contribute the smaller count, and x == k / 2
contributes half its count.
Time: O(n). Space: O(n).
"""
from collections import Counter


class Solution:
    def maxOperations(self, nums: list[int], k: int) -> int:
        counts = Counter(nums)
        pairs = 0
        for x, c in counts.items():
            y = k - x
            if x < y:
                pairs += min(c, counts.get(y, 0))
            elif x == y:
                pairs += c // 2
        return pairs


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxOperations([1, 2, 3, 4], 5) == 2
    assert sol.maxOperations([3, 1, 3, 4, 3], 6) == 1
    print("OK")
