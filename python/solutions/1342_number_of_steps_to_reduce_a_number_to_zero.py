"""
Steps to reach 0, halving even numbers and subtracting 1 from odd ones.
Approach: simulate directly.
Time: O(log num). Space: O(1).
"""


class Solution:
    def numberOfSteps(self, num: int) -> int:
        steps = 0
        while num:
            num = num // 2 if num % 2 == 0 else num - 1
            steps += 1
        return steps


if __name__ == "__main__":
    s = Solution()
    assert s.numberOfSteps(14) == 6
    assert s.numberOfSteps(8) == 4
    assert s.numberOfSteps(123) == 12
    print("OK")
