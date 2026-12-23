"""
Fewest columns to delete so the remaining rows are lexicographically sorted.
Approach: greedily keep a column unless it breaks a not-yet-decided adjacent row pair; mark pairs decided by a strict increase.
Time: O(rows * cols). Space: O(rows).
"""
from typing import List


class Solution:
    def minDeletionSize(self, strs: List[str]) -> int:
        decided = [False] * (len(strs) - 1)
        deletions = 0
        for col in zip(*strs):
            if any(not decided[i] and col[i] > col[i + 1] for i in range(len(col) - 1)):
                deletions += 1
                continue
            for i in range(len(col) - 1):
                if col[i] < col[i + 1]:
                    decided[i] = True
        return deletions


if __name__ == "__main__":
    sol = Solution()
    assert sol.minDeletionSize(["ca", "bb", "ac"]) == 1
    assert sol.minDeletionSize(["xc", "yb", "za"]) == 0
    assert sol.minDeletionSize(["zyx", "wvu", "tsr"]) == 3
    print("OK")
