"""
Are the two strings anagrams (same letters, same multiplicities)?
Approach: compare character counts.
Time: O(n). Space: O(alphabet).
"""
from collections import Counter


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return Counter(s) == Counter(t)


if __name__ == "__main__":
    sol = Solution()
    assert sol.isAnagram("anagram", "nagaram") is True
    assert sol.isAnagram("rat", "car") is False
    print("OK")
