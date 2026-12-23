"""
Summary: Starting with one A, copy-all and paste operations; minimum steps to
reach exactly n As.
Approach: The optimum factors n: sum of prime factors, since building a
factor p block costs p steps (one copy, p-1 pastes).
Time: O(sqrt(n)). Space: O(1).
"""


class Solution:
    def minSteps(self, n: int) -> int:
        ans = 0
        d = 2
        while d * d <= n:
            while n % d == 0:
                ans += d
                n //= d
            d += 1
        if n > 1:
            ans += n
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.minSteps(3) == 3
    assert s.minSteps(1) == 0
    print("OK")
