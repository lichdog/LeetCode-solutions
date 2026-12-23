"""
All distinct values x^i + y^j not exceeding bound.
Approach: enumerate powers of x and y (stopping at 1 for base 1) and combine.
Time: O(log bound squared). Space: O(number of results).
"""
from typing import List


class Solution:
    def powerfulIntegers(self, x: int, y: int, bound: int) -> List[int]:
        def powers(base):
            vals, v = [], 1
            while v < bound:
                vals.append(v)
                if base == 1:
                    break
                v *= base
            return vals

        return sorted({a + b for a in powers(x) for b in powers(y) if a + b <= bound})


if __name__ == "__main__":
    sol = Solution()
    assert sol.powerfulIntegers(2, 3, 10) == [2, 3, 4, 5, 7, 9, 10]
    assert sol.powerfulIntegers(3, 5, 15) == [2, 4, 6, 8, 10, 14]
    print("OK")
