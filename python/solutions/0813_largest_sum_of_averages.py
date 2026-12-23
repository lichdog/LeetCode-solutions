"""
Partition into at most k groups maximising the sum of group averages.
Approach: DP over prefix length and groups used, prefix sums for segment
averages.
Time: O(k n^2). Space: O(n).
"""
from typing import List


class Solution:
    def largestSumOfAverages(self, nums: List[int], k: int) -> float:
        n = len(nums); pre = [0]
        for x in nums:
            pre.append(pre[-1] + x)
        dp = [(pre[i]/i if i else 0.0) for i in range(n+1)]
        for _ in range(2, k+1):
            dp = [0.0] + [max(dp[j] + (pre[i]-pre[j])/(i-j)
                              for j in range(i)) for i in range(1, n+1)]
        return dp[n]


if __name__ == "__main__":
    s = Solution()
    assert abs(s.largestSumOfAverages([9,1,2,3,9], 3) - 20) < 1e-9
    assert abs(s.largestSumOfAverages([1,2,3,4,5,6,7], 4) - 20.5) < 1e-9
    print("OK")
