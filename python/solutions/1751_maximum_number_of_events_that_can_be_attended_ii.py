"""
Each event occupies a whole inclusive day range and pays a value; attend
at most k events, never overlapping (an event starting on the day another
ends still clashes), so as to maximise the total value collected.

Approach: sort events by end day. For each event, binary search the end
days for how many earlier events finish strictly before it starts; those
are exactly the events it can follow. Then run a knapsack-style DP over
the number of events attended: dp[i] is the best total using the first i
events (in end-day order) with the current allowance, either skipping
event i or taking it on top of the best total over its compatible prefix
with one fewer event. Repeat for allowances 1..k, keeping two rows, and
stop early once an extra allowance no longer improves the answer.

Time: O(k * n log n). Space: O(n).
"""

from bisect import bisect_left
from typing import List


class Solution:
    def maxValue(self, events: List[List[int]], k: int) -> int:
        events.sort(key=lambda e: e[1])
        n = len(events)
        ends = [e[1] for e in events]
        # compat[i] = number of events (a prefix, since sorted by end day)
        # that end before event i starts, i.e. can precede it.
        compat = [bisect_left(ends, e[0]) for e in events]

        prev = [0] * (n + 1)  # best totals with one fewer event allowed
        for _ in range(min(k, n)):
            cur = [0] * (n + 1)
            for i, (_, _, value) in enumerate(events):
                take = prev[compat[i]] + value
                cur[i + 1] = cur[i] if cur[i] >= take else take
            if cur == prev:
                break
            prev = cur
        return prev[n]


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxValue([[1, 2, 4], [3, 4, 3], [2, 3, 1]], 2) == 7
    assert sol.maxValue([[1, 2, 4], [3, 4, 3], [2, 3, 10]], 2) == 10
    assert sol.maxValue([[1, 1, 1], [2, 2, 2], [3, 3, 3], [4, 4, 4]], 3) == 9
    print("OK")
