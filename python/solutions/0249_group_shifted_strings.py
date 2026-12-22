"""
Group strings that are shifts of one another (each letter moved by
the same amount, wrapping around the alphabet).
Approach: hash each string by its tuple of gaps between consecutive
letters, which shifting leaves unchanged.
Time: O(total length). Space: O(total length).
"""
from collections import defaultdict
from typing import List


class Solution:
    def groupStrings(self, strings: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for s in strings:
            key = tuple((ord(s[i + 1]) - ord(s[i])) % 26
                        for i in range(len(s) - 1))
            groups[key].append(s)
        return list(groups.values())


if __name__ == "__main__":
    sol = Solution()
    result = sol.groupStrings(
        ["abc", "bcd", "acef", "xyz", "az", "ba", "a", "z"])
    expected = [["acef"], ["a", "z"], ["abc", "bcd", "xyz"], ["az", "ba"]]
    assert sorted(sorted(g) for g in result) == sorted(sorted(g) for g in expected)
    assert sol.groupStrings(["a"]) == [["a"]]
    print("OK")
