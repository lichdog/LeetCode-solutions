"""
A word is good if it can be formed from the given characters, each used
at most once; return the total length of all good words.
Approach: count the available characters once, then check each word's
own counts against them.
Time: O(total letters). Space: O(alphabet).
"""
from collections import Counter
from typing import List


class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        have = Counter(chars)
        total = 0
        for word in words:
            need = Counter(word)
            if all(need[ch] <= have[ch] for ch in need):
                total += len(word)
        return total


if __name__ == "__main__":
    sol = Solution()
    assert sol.countCharacters(["cat", "bt", "hat", "tree"], "atach") == 6
    assert sol.countCharacters(
        ["hello", "world", "leetcode"], "welldonehoneyr") == 10
    print("OK")
