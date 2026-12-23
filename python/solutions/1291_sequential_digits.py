"""
Return, in increasing order, the integers in [low, high] whose decimal
digits are consecutive and increasing by one.
Approach: generate every such number by choosing a starting digit and
length (at most 36 of them), then filter and sort.
Time: O(1). Space: O(1).
"""
from typing import List


class Solution:
    def sequentialDigits(self, low: int, high: int) -> List[int]:
        digits = "123456789"
        ans = []
        for length in range(2, 10):
            for start in range(10 - length):
                value = int(digits[start:start + length])
                if low <= value <= high:
                    ans.append(value)
        return sorted(ans)


if __name__ == "__main__":
    sol = Solution()
    assert sol.sequentialDigits(100, 300) == [123, 234]
    assert sol.sequentialDigits(1000, 13000) == [
        1234, 2345, 3456, 4567, 5678, 6789, 12345]
    print("OK")
