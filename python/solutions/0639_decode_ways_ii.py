"""
Summary: Count decodings of a digit string where * stands for any digit 1-9
and letters map to 1-26, modulo 1e9+7.
Approach: DP over prefixes: ways for a single character plus ways for a valid
two-character code, counting * possibilities in each position.
Time: O(n). Space: O(1).
"""


class Solution:
    def numDecodings(self, s: str) -> int:
        mod = 10 ** 9 + 7

        def single(ch):
            return 9 if ch == "*" else (0 if ch == "0" else 1)

        def pair(a, b):
            if a == "*" and b == "*":
                return 15
            if a == "*":
                return 2 if b <= "6" else 1
            if b == "*":
                return 9 if a == "1" else (6 if a == "2" else 0)
            return 1 if 10 <= int(a + b) <= 26 else 0

        prev2, prev1 = 1, single(s[0])
        for i in range(1, len(s)):
            cur = (prev1 * single(s[i]) + prev2 * pair(s[i - 1], s[i])) % mod
            prev2, prev1 = prev1, cur
        return prev1


if __name__ == "__main__":
    s = Solution()
    assert s.numDecodings("*") == 9
    assert s.numDecodings("1*") == 18
    assert s.numDecodings("2*") == 15
    print("OK")
