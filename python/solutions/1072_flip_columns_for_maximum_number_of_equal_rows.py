"""
Flip any columns (same flips for all rows) to maximise rows whose entries are all equal.
Approach: rows that can become uniform share a pattern up to complement; count the commonest normalised pattern.
Time: O(rows * cols). Space: O(rows * cols).
"""
from collections import Counter
from typing import List


class Solution:
    def maxEqualRowsAfterFlips(self, matrix: List[List[int]]) -> int:
        patterns = Counter()
        for row in matrix:
            key = tuple(x ^ row[0] for x in row)
            patterns[key] += 1
        return max(patterns.values())


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxEqualRowsAfterFlips([[0, 1], [1, 1]]) == 1
    assert sol.maxEqualRowsAfterFlips([[0, 1], [1, 0]]) == 2
    assert sol.maxEqualRowsAfterFlips([[0, 0, 0], [0, 0, 1], [1, 1, 0]]) == 2
    print("OK")
