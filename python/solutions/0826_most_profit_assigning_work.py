"""
Each worker takes the most profitable job they are able to do; sum it.
Approach: sort jobs by difficulty with running max profit, binary search
each worker.
Time: O((n+m) log n). Space: O(n).
"""
from typing import List
from bisect import bisect_right


class Solution:
    def maxProfitAssignment(self, difficulty: List[int], profit: List[int],
                            worker: List[int]) -> int:
        diffs, best, cur = [], [], 0
        for d, p in sorted(zip(difficulty, profit)):
            cur = max(cur, p); diffs.append(d); best.append(cur)
        ans = 0
        for w in worker:
            i = bisect_right(diffs, w) - 1
            if i >= 0:
                ans += best[i]
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.maxProfitAssignment([2,4,6,8,10], [10,20,30,40,50],
                                 [4,5,6,7]) == 100
    assert s.maxProfitAssignment([85,47,57], [24,66,99], [40,25,25]) == 0
    print("OK")
