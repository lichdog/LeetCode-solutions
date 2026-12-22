"""
Shortest distance between occurrences of two distinct words in a list.
Approach: one pass remembering the latest index of each word and
updating the best gap whenever either appears.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def shortestDistance(self, wordsDict: List[str], word1: str,
                         word2: str) -> int:
        last1 = last2 = -1
        best = len(wordsDict)
        for i, word in enumerate(wordsDict):
            if word == word1:
                last1 = i
            elif word == word2:
                last2 = i
            else:
                continue
            if last1 != -1 and last2 != -1:
                best = min(best, abs(last1 - last2))
        return best


if __name__ == "__main__":
    sol = Solution()
    words = ["practice", "makes", "perfect", "coding", "makes"]
    assert sol.shortestDistance(words, "coding", "practice") == 3
    assert sol.shortestDistance(words, "makes", "coding") == 1
    print("OK")
