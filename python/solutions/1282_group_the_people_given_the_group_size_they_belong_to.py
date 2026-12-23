"""
Each person belongs to a group of the stated size; partition everyone
into groups of exactly those sizes (any valid grouping).
Approach: bucket people by required group size and chunk each bucket
into groups of that size.
Time: O(n). Space: O(n).
"""
from collections import defaultdict
from typing import List


class Solution:
    def groupThePeople(self, groupSizes: List[int]) -> List[List[int]]:
        buckets = defaultdict(list)
        for person, size in enumerate(groupSizes):
            buckets[size].append(person)
        ans = []
        for size, people in buckets.items():
            for i in range(0, len(people), size):
                ans.append(people[i:i + size])
        return ans


if __name__ == "__main__":
    sol = Solution()
    got = sol.groupThePeople([3, 3, 3, 3, 3, 1, 3])
    assert sorted(map(sorted, got)) == sorted(
        map(sorted, [[5], [0, 1, 2], [3, 4, 6]]))
    got = sol.groupThePeople([2, 1, 3, 3, 3, 2])
    assert sorted(map(sorted, got)) == sorted(
        map(sorted, [[1], [0, 5], [2, 3, 4]]))
    print("OK")
