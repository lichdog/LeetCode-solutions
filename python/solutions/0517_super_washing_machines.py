"""
Summary: Machines in a row pass dresses to neighbours each move; minimum moves
to equalise counts, or -1 if the total is not divisible by the count.
Approach: Prefix imbalance: each boundary must carry the prefix surplus, and a
machine shedding to both sides needs its own surplus in moves; take the max.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def findMinMoves(self, machines: List[int]) -> int:
        total = sum(machines)
        n = len(machines)
        if total % n:
            return -1
        target = total // n
        ans = balance = 0
        for load in machines:
            diff = load - target
            balance += diff
            ans = max(ans, abs(balance), diff)
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.findMinMoves([1, 0, 5]) == 3
    assert s.findMinMoves([0, 3, 0]) == 2
    assert s.findMinMoves([0, 2, 0]) == -1
    print("OK")
