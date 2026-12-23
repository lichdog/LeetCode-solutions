"""
Fewest boats (capacity limit, at most two people each) for everyone.
Approach: sort; pair the heaviest remaining person with the lightest if
they fit together.
Time: O(n log n). Space: O(1).
"""
from typing import List


class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        i, j, boats = 0, len(people)-1, 0
        while i <= j:
            if people[i] + people[j] <= limit:
                i += 1
            j -= 1; boats += 1
        return boats


if __name__ == "__main__":
    s = Solution()
    assert s.numRescueBoats([1,2], 3) == 1
    assert s.numRescueBoats([3,2,2,1], 3) == 3
    assert s.numRescueBoats([3,5,3,4], 5) == 4
    print("OK")
