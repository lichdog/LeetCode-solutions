"""
Build a 2-row binary matrix with the given row sums (upper, lower) and
column sums, or return [] if impossible.
Approach: columns summing to 2 or 0 are forced; for columns summing to
1, greedily give the 1 to the row that still needs more ones.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def reconstructMatrix(self, upper: int, lower: int,
                          colsum: List[int]) -> List[List[int]]:
        if upper + lower != sum(colsum):
            return []
        top = [0] * len(colsum)
        bottom = [0] * len(colsum)
        for i, col in enumerate(colsum):
            if col == 2:
                top[i] = bottom[i] = 1
                upper -= 1
                lower -= 1
        if upper < 0 or lower < 0:
            return []
        for i, col in enumerate(colsum):
            if col == 1:
                if upper >= lower and upper > 0:
                    top[i] = 1
                    upper -= 1
                elif lower > 0:
                    bottom[i] = 1
                    lower -= 1
                else:
                    return []
        if upper or lower:
            return []
        return [top, bottom]


if __name__ == "__main__":
    sol = Solution()
    assert sol.reconstructMatrix(2, 1, [1, 1, 1]) == [[1, 1, 0], [0, 0, 1]]
    colsum = [2, 1, 2, 0, 1, 0, 1, 2, 0, 1]
    matrix = sol.reconstructMatrix(5, 5, colsum)
    assert [sum(row) for row in matrix] == [5, 5]
    assert [a + b for a, b in zip(*matrix)] == colsum
    print("OK")
