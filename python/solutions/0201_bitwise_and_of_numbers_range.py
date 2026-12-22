"""
Summary: Compute the bitwise AND of every integer from left to right.
Approach: Any bit that changes within the range becomes zero, so only the
common binary prefix of the two endpoints survives. Shift both right until
they match, then shift back.
Complexity: O(log n) time, O(1) space.
"""

class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        shift = 0
        while left < right:
            left >>= 1
            right >>= 1
            shift += 1
        return left << shift

if __name__ == "__main__":
    s = Solution()
    assert s.rangeBitwiseAnd(5, 7) == 4
    assert s.rangeBitwiseAnd(0, 0) == 0
    assert s.rangeBitwiseAnd(1, 2147483647) == 0
    print("OK")
