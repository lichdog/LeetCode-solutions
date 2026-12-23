"""
Count index triples i<j<k whose ratings are strictly increasing or
strictly decreasing.
Approach: for each middle j, multiply smaller-left by larger-right counts
and vice versa.
Time: O(n^2). Space: O(1).
"""
from typing import List


class Solution:
    def numTeams(self, rating: List[int]) -> int:
        n, total = len(rating), 0
        for j in range(n):
            left_small = sum(rating[i] < rating[j] for i in range(j))
            left_big = j - left_small
            right_big = sum(rating[k] > rating[j] for k in range(j + 1, n))
            right_small = (n - j - 1) - right_big
            total += left_small * right_big + left_big * right_small
        return total


if __name__ == "__main__":
    s = Solution()
    assert s.numTeams([2, 5, 3, 4, 1]) == 3
    assert s.numTeams([2, 1, 3]) == 0
    assert s.numTeams([1, 2, 3, 4]) == 4
    print("OK")
