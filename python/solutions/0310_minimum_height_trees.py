"""
Roots that give the tree minimum height (its centre node or pair).
Approach: repeatedly peel leaves layer by layer until at most two nodes remain.
Time: O(n). Space: O(n).
"""
from collections import deque
from typing import List


class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        if n == 1:
            return [0]
        neighbours = [set() for _ in range(n)]
        for a, b in edges:
            neighbours[a].add(b)
            neighbours[b].add(a)
        leaves = deque(i for i in range(n) if len(neighbours[i]) == 1)
        remaining = n
        while remaining > 2:
            remaining -= len(leaves)
            for _ in range(len(leaves)):
                leaf = leaves.popleft()
                nxt = neighbours[leaf].pop()
                neighbours[nxt].discard(leaf)
                if len(neighbours[nxt]) == 1:
                    leaves.append(nxt)
        return list(leaves)


if __name__ == "__main__":
    sol = Solution()
    assert sol.findMinHeightTrees(4, [[1, 0], [1, 2], [1, 3]]) == [1]
    assert sorted(sol.findMinHeightTrees(
        6, [[3, 0], [3, 1], [3, 2], [3, 4], [5, 4]])) == [3, 4]
    print("OK")
