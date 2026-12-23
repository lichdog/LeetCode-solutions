"""
Index of the first character that occurs exactly once, or -1.
Approach: count all characters, then rescan in order for a count of one.
Time: O(n). Space: O(alphabet).
"""
from collections import Counter


class Solution:
    def firstUniqChar(self, s: str) -> int:
        counts = Counter(s)
        for i, ch in enumerate(s):
            if counts[ch] == 1:
                return i
        return -1


if __name__ == "__main__":
    sol = Solution()
    assert sol.firstUniqChar("leetcode") == 0
    assert sol.firstUniqChar("loveleetcode") == 2
    assert sol.firstUniqChar("aabb") == -1
    print("OK")
