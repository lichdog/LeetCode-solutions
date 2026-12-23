"""
The k-th smallest divisor of n, or -1 if there are fewer.
Approach: scan divisors up to n in order.
Time: O(n). Space: O(1).
"""


class Solution:
    def kthFactor(self, n: int, k: int) -> int:
        for d in range(1, n + 1):
            if n % d == 0:
                k -= 1
                if k == 0:
                    return d
        return -1


if __name__ == "__main__":
    s = Solution()
    assert s.kthFactor(12, 3) == 3
    assert s.kthFactor(7, 2) == 7
    assert s.kthFactor(4, 4) == -1
    print("OK")
