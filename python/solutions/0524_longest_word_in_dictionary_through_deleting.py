"""
Summary: Longest dictionary word obtainable by deleting characters from s;
ties go to the lexicographically smallest, or empty if none.
Approach: Test each word as a subsequence of s and keep the best by length
then lexicographic order.
Time: O(d * |s|). Space: O(1) extra.
"""
from typing import List


class Solution:
    def findLongestWord(self, s: str, dictionary: List[str]) -> str:
        best = ""
        for word in dictionary:
            it = iter(s)
            if all(ch in it for ch in word):
                if len(word) > len(best) or (len(word) == len(best) and word < best):
                    best = word
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.findLongestWord("abpcplea", ["ale", "apple", "monkey", "plea"]) == "apple"
    assert s.findLongestWord("abpcplea", ["a", "b", "c"]) == "a"
    print("OK")
