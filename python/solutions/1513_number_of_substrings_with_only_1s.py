"""
Count substrings consisting only of 1s, modulo 1e9+7.
Approach: a run of L ones contributes L(L+1)/2 substrings.
Time: O(n). Space: O(1).
"""


class Solution:
    def numSub(self, s: str) -> int:
        total = run = 0
        for ch in s:
            run = run + 1 if ch == "1" else 0
            total += run
        return total % (10 ** 9 + 7)


if __name__ == "__main__":
    s = Solution()
    assert s.numSub("0110111") == 9
    assert s.numSub("101") == 2
    assert s.numSub("111111") == 21
    assert s.numSub("000") == 0
    print("OK")
