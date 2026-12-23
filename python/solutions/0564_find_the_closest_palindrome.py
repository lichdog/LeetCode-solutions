"""
Summary: Closest palindrome to a given integer string, not equal to it; ties
go to the smaller one.
Approach: Candidate palindromes come from mirroring the left half, the half
plus/minus one, and the 999.../100...001 boundaries; pick the best by distance
then value.
Time: O(d). Space: O(d).
"""


class Solution:
    def nearestPalindromic(self, n: str) -> str:
        length = len(n)
        value = int(n)
        candidates = {10 ** (length - 1) - 1, 10 ** length + 1}
        half = int(n[:(length + 1) // 2])
        for h in (half - 1, half, half + 1):
            s = str(h)
            mirror = s + (s[-2::-1] if length % 2 else s[::-1])
            candidates.add(int(mirror))
        candidates.discard(value)
        return str(min(candidates, key=lambda c: (abs(c - value), c)))


if __name__ == "__main__":
    s = Solution()
    assert s.nearestPalindromic("123") == "121"
    assert s.nearestPalindromic("1") == "0"
    print("OK")
