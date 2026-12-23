"""
Maximum combined sum of two non-overlapping subarrays of lengths firstLen and secondLen, in either order.
Approach: prefix sums; scan once tracking best first-length window before each second-length window and vice versa.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def maxSumTwoNoOverlap(self, nums: List[int], firstLen: int, secondLen: int) -> int:
        prefix = [0]
        for x in nums:
            prefix.append(prefix[-1] + x)

        def window(end, length):
            return prefix[end] - prefix[end - length]

        def best_order(len_a, len_b):
            best_a = window(len_a, len_a)
            best = 0
            for end in range(len_a + len_b, len(nums) + 1):
                best_a = max(best_a, window(end - len_b, len_a))
                best = max(best, best_a + window(end, len_b))
            return best

        return max(best_order(firstLen, secondLen), best_order(secondLen, firstLen))


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxSumTwoNoOverlap([0, 6, 5, 2, 2, 5, 1, 9, 4], 1, 2) == 20
    assert sol.maxSumTwoNoOverlap([3, 8, 1, 3, 2, 1, 8, 9, 0], 3, 2) == 29
    assert sol.maxSumTwoNoOverlap([2, 1, 5, 6, 0, 9, 5, 0, 3, 8], 4, 3) == 31
    print("OK")
