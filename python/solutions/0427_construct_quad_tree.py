"""
427. Construct Quad Tree (Medium) - Divide & Conquer
Summary: Build quad tree for a binary grid; leaf if region uniform.
Approach: Recursively check region uniformity; if uniform make leaf,
else split into four quadrants (TL, TR, BL, BR) as children.
Complexity: O(n^2 log n) naive uniformity scans, O(n^2) nodes worst.
"""
from typing import List

class Node:
    def __init__(self, val, isLeaf, topLeft=None, topRight=None,
                 bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight

class Solution:
    def construct(self, grid: List[List[int]]) -> Node:
        def build(r, c, size):
            first = grid[r][c]
            if all(grid[i][j] == first
                   for i in range(r, r + size) for j in range(c, c + size)):
                return Node(bool(first), True)
            half = size // 2
            return Node(True, False,
                        build(r, c, half),
                        build(r, c + half, half),
                        build(r + half, c, half),
                        build(r + half, c + half, half))
        return build(0, 0, len(grid))

if __name__ == "__main__":
    def serialize(root):
        # LeetCode level-order with nulls, trailing nulls trimmed
        from collections import deque
        out, q = [], deque([root])
        while q:
            node = q.popleft()
            if node is None:
                out.append(None)
                continue
            out.append([1 if node.isLeaf else 0, 1 if node.val else 0])
            if not node.isLeaf:
                q.extend([node.topLeft, node.topRight,
                          node.bottomLeft, node.bottomRight])
            else:
                q.extend([None, None, None, None])
        while out and out[-1] is None:
            out.pop()
        return out
    s = Solution()
    assert serialize(s.construct([[0,1],[1,0]])) == [
        [0,1],[1,0],[1,1],[1,1],[1,0]]
    grid = [[1,1,1,1,0,0,0,0],[1,1,1,1,0,0,0,0],[1,1,1,1,1,1,1,1],
            [1,1,1,1,1,1,1,1],[1,1,1,1,0,0,0,0],[1,1,1,1,0,0,0,0],
            [1,1,1,1,0,0,0,0],[1,1,1,1,0,0,0,0]]
    assert serialize(s.construct(grid)) == [
        [0,1],[1,1],[0,1],[1,1],[1,0],None,None,None,None,
        [1,0],[1,0],[1,1],[1,1]]
    print("OK")
