"""
Summary: Rank athletes by score: top three get medal names, the rest their
1-based rank as a string, reported in the original order.
Approach: Sort indices by score descending and label them in that order.
Time: O(n log n). Space: O(n).
"""
from typing import List


class Solution:
    def findRelativeRanks(self, score: List[int]) -> List[str]:
        order = sorted(range(len(score)), key=lambda i: -score[i])
        ans = [""] * len(score)
        medals = ["Gold Medal", "Silver Medal", "Bronze Medal"]
        for rank, i in enumerate(order):
            ans[i] = medals[rank] if rank < 3 else str(rank + 1)
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.findRelativeRanks([5, 4, 3, 2, 1]) == [
        "Gold Medal", "Silver Medal", "Bronze Medal", "4", "5"]
    assert s.findRelativeRanks([10, 3, 8, 9, 4]) == [
        "Gold Medal", "5", "Bronze Medal", "Silver Medal", "4"]
    print("OK")
