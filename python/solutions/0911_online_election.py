"""
Given votes over time, answer who leads at a query time (ties go to the
most recent vote among leaders).
Approach: precompute the leader after each vote; binary search times.
Time: O(n) build, O(log n) query. Space: O(n).
"""
from typing import List
from bisect import bisect_right
from collections import Counter


class TopVotedCandidate:
    def __init__(self, persons: List[int], times: List[int]):
        self.times = times
        self.leaders = []
        counts = Counter(); leader = -1
        for p in persons:
            counts[p] += 1
            if counts[p] >= counts[leader]:
                leader = p
            self.leaders.append(leader)

    def q(self, t: int) -> int:
        return self.leaders[bisect_right(self.times, t) - 1]


if __name__ == "__main__":
    top = TopVotedCandidate([0,1,1,0,0,1,0], [0,5,10,15,20,25,30])
    assert [top.q(t) for t in [3,12,25,15,24,8]] == [0,1,1,0,0,1]
    print("OK")
