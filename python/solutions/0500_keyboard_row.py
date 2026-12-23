"""
Words that can be typed using letters from a single row of a QWERTY keyboard.
Approach: map each letter to its row and keep words whose letters all share
one row.
Time: O(total letters). Space: O(alphabet).
"""
from typing import List


class Solution:
    def findWords(self, words: List[str]) -> List[str]:
        row_of = {}
        for row, letters in enumerate(
                ("qwertyuiop", "asdfghjkl", "zxcvbnm")):
            for ch in letters:
                row_of[ch] = row
        return [w for w in words
                if len({row_of[ch] for ch in w.lower()}) == 1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.findWords(
        ["Hello", "Alaska", "Dad", "Peace"]) == ["Alaska", "Dad"]
    assert sol.findWords(["omk"]) == []
    assert sol.findWords(["adsdf", "sfd"]) == ["adsdf", "sfd"]
    print("OK")
