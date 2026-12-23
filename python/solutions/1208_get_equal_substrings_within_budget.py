"""
Changing s[i] to t[i] costs the absolute difference of their codes;
return the longest substring of s convertible to the matching substring
of t within maxCost.
Approach: sliding window over positions keeping the total conversion
cost inside the window at most maxCost.
Time: O(n). Space: O(1).
"""


class Solution:
    def equalSubstring(self, s: str, t: str, maxCost: int) -> int:
        left = 0
        cost = 0
        best = 0
        for right in range(len(s)):
            cost += abs(ord(s[right]) - ord(t[right]))
            while cost > maxCost:
                cost -= abs(ord(s[left]) - ord(t[left]))
                left += 1
            best = max(best, right - left + 1)
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.equalSubstring("abcd", "bcdf", 3) == 3
    assert sol.equalSubstring("abcd", "cdef", 3) == 1
    assert sol.equalSubstring("abcd", "acde", 0) == 1
    print("OK")
