"""
Words that appear as a substring of another word in the array.
Approach: pairwise containment check.
Time: O(n^2 * L). Space: O(n).
"""
from typing import List


class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        return [w for i, w in enumerate(words)
                if any(w in other for j, other in enumerate(words) if j != i)]


if __name__ == "__main__":
    s = Solution()
    assert sorted(s.stringMatching(["mass", "as", "hero", "superhero"])) == ["as", "hero"]
    assert sorted(s.stringMatching(["leetcode", "et", "code"])) == ["code", "et"]
    assert s.stringMatching(["blue", "green", "bu"]) == []
    print("OK")
