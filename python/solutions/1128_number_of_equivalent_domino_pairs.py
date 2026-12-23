"""
Count pairs of dominoes that are equivalent, where [a, b] equals [b, a].
Approach: normalise each domino to a sorted tuple, count how many of
each have been seen, and add that count for every new domino.
Time: O(n). Space: O(n).
"""
from collections import Counter
from typing import List


class Solution:
    def numEquivDominoPairs(self, dominoes: List[List[int]]) -> int:
        seen = Counter()
        ans = 0
        for a, b in dominoes:
            key = (a, b) if a <= b else (b, a)
            ans += seen[key]
            seen[key] += 1
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.numEquivDominoPairs([[1, 2], [2, 1], [3, 4], [5, 6]]) == 1
    assert sol.numEquivDominoPairs(
        [[1, 2], [1, 2], [1, 1], [1, 2], [2, 2]]) == 3
    print("OK")
