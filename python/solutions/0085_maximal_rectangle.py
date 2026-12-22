"""
Find the largest all-ones rectangle in a binary matrix.
Approach: accumulate column heights row by row and solve each row as a histogram with a monotonic stack.
Time: O(rows * cols). Space: O(cols).
"""
from typing import List


class Solution:
    def maximalRectangle(self, matrix: List[List[str]]) -> int:
        if not matrix:
            return 0
        heights = [0] * len(matrix[0])
        best = 0
        for row in matrix:
            for j, cell in enumerate(row):
                heights[j] = heights[j] + 1 if cell == "1" else 0
            stack = []
            for i, h in enumerate(heights + [0]):
                while stack and heights[stack[-1]] > h:
                    height = heights[stack.pop()]
                    left = stack[-1] if stack else -1
                    best = max(best, height * (i - left - 1))
                stack.append(i)
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.maximalRectangle([["1", "0", "1", "0", "0"], ["1", "0", "1", "1", "1"], ["1", "1", "1", "1", "1"], ["1", "0", "0", "1", "0"]]) == 6
    assert sol.maximalRectangle([["0"]]) == 0
    assert sol.maximalRectangle([["1"]]) == 1
    print("OK")
