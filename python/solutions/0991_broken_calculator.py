"""
Fewest operations (double, or subtract one) to turn startValue into target.
Approach: work backwards from target: halve when even, increment when odd.
Time: O(log target). Space: O(1).
"""


class Solution:
    def brokenCalc(self, startValue: int, target: int) -> int:
        ops = 0
        while target > startValue:
            target = target // 2 if target % 2 == 0 else target + 1
            ops += 1
        return ops + startValue - target


if __name__ == "__main__":
    sol = Solution()
    assert sol.brokenCalc(2, 3) == 2
    assert sol.brokenCalc(5, 8) == 2
    assert sol.brokenCalc(3, 10) == 3
    print("OK")
