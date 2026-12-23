"""
A string over QWER is balanced when each letter occurs n/4 times;
return the length of the shortest substring whose replacement can make
the whole string balanced.
Approach: sliding window for the substring to replace; it works when
every letter outside the window occurs at most n/4 times.
Time: O(n). Space: O(1).
"""
from collections import Counter


class Solution:
    def balancedString(self, s: str) -> int:
        n = len(s)
        limit = n // 4
        outside = Counter(s)
        if all(outside[ch] <= limit for ch in "QWER"):
            return 0
        best = n
        left = 0
        for right, ch in enumerate(s):
            outside[ch] -= 1
            while all(outside[c] <= limit for c in "QWER"):
                best = min(best, right - left + 1)
                outside[s[left]] += 1
                left += 1
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.balancedString("QWER") == 0
    assert sol.balancedString("QQWE") == 1
    assert sol.balancedString("QQQW") == 2
    assert sol.balancedString("QQQQ") == 3
    print("OK")
