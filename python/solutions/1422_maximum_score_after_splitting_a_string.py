"""
Best split of a binary string: zeros on the left plus ones on the right.
Approach: count total ones, then sweep the split point updating both sides.
Time: O(n). Space: O(1).
"""


class Solution:
    def maxScore(self, s: str) -> int:
        ones_right = s.count("1")
        zeros_left = best = 0
        for ch in s[:-1]:
            if ch == "0":
                zeros_left += 1
            else:
                ones_right -= 1
            best = max(best, zeros_left + ones_right)
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.maxScore("011101") == 5
    assert s.maxScore("00111") == 5
    assert s.maxScore("1111") == 3
    print("OK")
