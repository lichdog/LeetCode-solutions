"""
Words that immediately follow each occurrence of the bigram (first, second) in the text.
Approach: split into words and scan triples.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def findOcurrences(self, text: str, first: str, second: str) -> List[str]:
        words = text.split()
        return [words[i + 2] for i in range(len(words) - 2)
                if words[i] == first and words[i + 1] == second]


if __name__ == "__main__":
    sol = Solution()
    assert sol.findOcurrences("alice is a good girl she is a good student", "a", "good") == ["girl", "student"]
    assert sol.findOcurrences("we will we will rock you", "we", "will") == ["we", "rock"]
    print("OK")
