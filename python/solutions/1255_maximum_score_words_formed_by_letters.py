"""
Choose a subset of words formable from the given letters (each letter
used once) maximising the total score, where score gives each letter's
value.
Approach: backtrack over words, tracking remaining letter counts and
the score, taking a word only when its letters are available.
Time: O(2^words * word length). Space: O(words).
"""
from collections import Counter
from typing import List


class Solution:
    def maxScoreWords(self, words: List[str], letters: List[str],
                      score: List[int]) -> int:
        remaining = Counter(letters)
        word_data = []
        for word in words:
            counts = Counter(word)
            value = sum(score[ord(ch) - 97] for ch in word)
            word_data.append((counts, value))
        best = 0

        def dfs(i, total):
            nonlocal best
            best = max(best, total)
            if i == len(word_data):
                return
            counts, value = word_data[i]
            if all(remaining[ch] >= need for ch, need in counts.items()):
                for ch, need in counts.items():
                    remaining[ch] -= need
                dfs(i + 1, total + value)
                for ch, need in counts.items():
                    remaining[ch] += need
            dfs(i + 1, total)

        dfs(0, 0)
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxScoreWords(
        ["dog", "cat", "dad", "good"],
        ["a", "a", "c", "d", "d", "d", "g", "o", "o"],
        [1, 0, 9, 5, 0, 0, 3, 0, 0, 0, 0, 0, 0,
         0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]) == 23
    assert sol.maxScoreWords(
        ["xxxz", "ax", "bx", "cx"],
        ["z", "a", "b", "c", "x", "x", "x"],
        [4, 4, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
         0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 5, 10]) == 27
    assert sol.maxScoreWords(
        ["leetcode"], ["l", "e", "t", "c", "o", "d"],
        [0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 0,
         0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0]) == 0
    print("OK")
