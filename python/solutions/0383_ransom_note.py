"""
Can the ransom note be built from the magazine's letters, each used
at most once?
Approach: count magazine letters and spend them on the note.
Time: O(|note| + |magazine|). Space: O(alphabet).
"""
from collections import Counter


class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        have = Counter(magazine)
        for ch in ransomNote:
            if have[ch] == 0:
                return False
            have[ch] -= 1
        return True


if __name__ == "__main__":
    sol = Solution()
    assert sol.canConstruct("a", "b") is False
    assert sol.canConstruct("aa", "ab") is False
    assert sol.canConstruct("aa", "aab") is True
    print("OK")
