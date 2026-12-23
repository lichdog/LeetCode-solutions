"""
Can swapping exactly two characters of s produce goal?
Approach: equal strings need a repeated character; otherwise exactly two
positions must differ and cross-match.
Time: O(n). Space: O(1).
"""


class Solution:
    def buddyStrings(self, s: str, goal: str) -> bool:
        if len(s) != len(goal):
            return False
        if s == goal:
            return len(set(s)) < len(s)
        diff = [(a, b) for a, b in zip(s, goal) if a != b]
        return len(diff) == 2 and diff[0] == diff[1][::-1]


if __name__ == "__main__":
    s = Solution()
    assert s.buddyStrings("ab", "ba") is True
    assert s.buddyStrings("ab", "ab") is False
    assert s.buddyStrings("aa", "aa") is True
    print("OK")
