"""
A word is valid for a puzzle if it contains the puzzle's first letter
and every letter of the word appears in the puzzle. Count valid words
per puzzle.
Approach: encode each word as a 26-bit mask and count identical masks;
for a puzzle enumerate submasks of its letters that include the first
letter and sum the counts.
Time: O(words + puzzles * 2^6). Space: O(words).
"""
from collections import Counter
from typing import List


class Solution:
    def findNumOfValidWords(self, words: List[str],
                            puzzles: List[str]) -> List[int]:
        def mask(word):
            m = 0
            for ch in word:
                m |= 1 << (ord(ch) - 97)
            return m

        counts = Counter(mask(w) for w in words if len(set(w)) <= 7)
        ans = []
        for puzzle in puzzles:
            first = 1 << (ord(puzzle[0]) - 97)
            rest = mask(puzzle[1:])
            total = 0
            sub = rest
            while True:
                total += counts.get(sub | first, 0)
                if sub == 0:
                    break
                sub = (sub - 1) & rest
            ans.append(total)
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.findNumOfValidWords(
        ["aaaa", "asas", "able", "ability", "actt", "actor", "access"],
        ["aboveyz", "abrodyz", "abslute", "absoryz", "actresz", "gaswxyz"]
    ) == [1, 1, 3, 2, 4, 0]
    assert sol.findNumOfValidWords(
        ["apple", "pleas", "please"],
        ["aelwxyz", "aelpxyz", "aelpsxy", "saelpxy", "xaelpsy"]
    ) == [0, 1, 3, 2, 0]
    print("OK")
