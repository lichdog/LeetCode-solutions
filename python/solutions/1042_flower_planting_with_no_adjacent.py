"""
Assign each garden a flower type 1-4 so adjacent gardens differ; each garden has at most 3 neighbours.
Approach: greedy colouring avoiding neighbours' types.
Time: O(n + paths). Space: O(n + paths).
"""
from collections import defaultdict
from typing import List


class Solution:
    def gardenNoAdj(self, n: int, paths: List[List[int]]) -> List[int]:
        neighbours = defaultdict(list)
        for a, b in paths:
            neighbours[a - 1].append(b - 1)
            neighbours[b - 1].append(a - 1)
        answer = [0] * n
        for garden in range(n):
            used = {answer[other] for other in neighbours[garden]}
            answer[garden] = next(t for t in range(1, 5) if t not in used)
        return answer


if __name__ == "__main__":
    sol = Solution()
    for n, paths in ((3, [[1, 2], [2, 3], [3, 1]]),
                     (4, [[1, 2], [3, 4]]),
                     (4, [[1, 2], [2, 3], [3, 4], [4, 1], [1, 3], [2, 4]])):
        ans = sol.gardenNoAdj(n, paths)
        assert len(ans) == n and all(1 <= t <= 4 for t in ans)
        assert all(ans[a - 1] != ans[b - 1] for a, b in paths)
    print("OK")
