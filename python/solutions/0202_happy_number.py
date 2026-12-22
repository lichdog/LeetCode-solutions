"""
Repeatedly replace n by the sum of squares of its digits; happy if
this reaches 1 rather than cycling.
Approach: iterate, remembering visited values to detect a cycle.
Time: O(log n) per step, few steps. Space: O(number of steps).
"""


class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        while n != 1 and n not in seen:
            seen.add(n)
            n = sum(int(d) ** 2 for d in str(n))
        return n == 1


if __name__ == "__main__":
    sol = Solution()
    assert sol.isHappy(19) is True
    assert sol.isHappy(2) is False
    print("OK")
