"""
Group words that are anagrams of each other.
Approach: bucket by the word's sorted letters as a canonical key.
Time: O(n * k log k) for word length k. Space: O(n*k).
"""
from collections import defaultdict
from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for word in strs:
            groups["".join(sorted(word))].append(word)
        return list(groups.values())


if __name__ == "__main__":
    sol = Solution()
    result = sorted(sorted(g) for g in
                    sol.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
    assert result == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
    assert sol.groupAnagrams([""]) == [[""]]
    assert sol.groupAnagrams(["a"]) == [["a"]]
    print("OK")
