"""
Whether every binary string of length k occurs in s.
Approach: collect distinct length-k substrings; need all 2^k of them.
Time: O(n k). Space: O(2^k * k).
"""


class Solution:
    def hasAllCodes(self, s: str, k: int) -> bool:
        seen = {s[i:i + k] for i in range(len(s) - k + 1)}
        return len(seen) == 2 ** k


if __name__ == "__main__":
    s = Solution()
    assert s.hasAllCodes("00110110", 2) is True
    assert s.hasAllCodes("0110", 1) is True
    assert s.hasAllCodes("0110", 2) is False
    print("OK")
