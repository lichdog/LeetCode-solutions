"""
Summary: Compute the n-th Fibonacci number with F(0)=0 and F(1)=1.
Approach: Iterate keeping only the last two values.
Time: O(n). Space: O(1).
"""


class Solution:
    def fib(self, n: int) -> int:
        a, b = 0, 1
        for _ in range(n):
            a, b = b, a + b
        return a


if __name__ == "__main__":
    s = Solution()
    assert s.fib(2) == 1
    assert s.fib(3) == 2
    assert s.fib(4) == 3
    print("OK")
