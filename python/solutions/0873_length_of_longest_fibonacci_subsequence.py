"""
Length of the longest Fibonacci-like subsequence (at least 3), or 0.
Approach: DP over index pairs using a value-to-index map to find the
preceding term.
Time: O(n^2). Space: O(n^2).
"""
from typing import List


class Solution:
    def lenLongestFibSubseq(self, arr: List[int]) -> int:
        pos = {x: i for i, x in enumerate(arr)}
        dp = {}
        ans = 0
        for j in range(len(arr)):
            for i in range(j):
                k = pos.get(arr[j] - arr[i], -1)
                if k >= 0 and k < i and arr[j] - arr[i] < arr[i]:
                    dp[(i, j)] = dp.get((k, i), 2) + 1
                    ans = max(ans, dp[(i, j)])
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.lenLongestFibSubseq([1,2,3,4,5,6,7,8]) == 5
    assert s.lenLongestFibSubseq([1,3,7,11,12,14,18]) == 3
    print("OK")
