"""
Tribonacci numbers: T0=0, T1=T2=1, and each later term is the sum of the
previous three. Return Tn.
Approach: iterate keeping only the last three values.
Time: O(n). Space: O(1).
"""


class Solution:
    def tribonacci(self, n: int) -> int:
        a, b, c = 0, 1, 1
        if n == 0:
            return a
        if n <= 2:
            return 1
        for _ in range(n - 2):
            a, b, c = b, c, a + b + c
        return c


if __name__ == "__main__":
    sol = Solution()
    assert sol.tribonacci(4) == 4
    assert sol.tribonacci(25) == 1389537
    print("OK")
