"""
Summary: Count ways to climb n steps taking one or two steps at a time.
Approach: Ways to reach a step equal the sum of ways to reach the previous
two steps; iterate keeping only those two values.
Complexity: O(n) time, O(1) space.
"""

class Solution:
    def climbStairs(self, n: int) -> int:
        a, b = 1, 1
        for _ in range(n):
            a, b = b, a + b
        return a

if __name__ == "__main__":
    s = Solution()
    assert s.climbStairs(2) == 2
    assert s.climbStairs(3) == 3
    print("OK")
