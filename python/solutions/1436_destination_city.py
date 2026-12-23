"""
Final city of a set of paths that form a single chain.
Approach: the destination is the city that is never a departure.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def destCity(self, paths: List[List[str]]) -> str:
        departures = {a for a, _ in paths}
        return next(b for _, b in paths if b not in departures)


if __name__ == "__main__":
    s = Solution()
    assert s.destCity([["London", "New York"], ["New York", "Lima"], ["Lima", "Sao Paulo"]]) == "Sao Paulo"
    assert s.destCity([["B", "C"], ["D", "B"], ["C", "A"]]) == "A"
    assert s.destCity([["A", "Z"]]) == "Z"
    print("OK")
