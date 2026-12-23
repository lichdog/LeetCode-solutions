"""
Summary: A word uses capitals correctly if it is all upper, all lower, or only
its first letter is upper.
Approach: Check those three patterns directly.
Time: O(n). Space: O(n) for the transformed copies.
"""


class Solution:
    def detectCapitalUse(self, word: str) -> bool:
        return word.isupper() or word.islower() or word.istitle()


if __name__ == "__main__":
    s = Solution()
    assert s.detectCapitalUse("USA") is True
    assert s.detectCapitalUse("FlaG") is False
    print("OK")
