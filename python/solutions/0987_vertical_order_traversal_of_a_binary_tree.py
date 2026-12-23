"""
Nodes grouped by column; within a column order by row, then by value.
Approach: DFS recording (column, row, value), then sort each column.
Time: O(n log n). Space: O(n).
"""
from collections import defaultdict
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def verticalTraversal(self, root: Optional[TreeNode]) -> List[List[int]]:
        cols = defaultdict(list)

        def dfs(node, r, c):
            if node is None:
                return
            cols[c].append((r, node.val))
            dfs(node.left, r + 1, c - 1)
            dfs(node.right, r + 1, c + 1)

        dfs(root, 0, 0)
        return [[v for _, v in sorted(cols[c])] for c in sorted(cols)]


def build(vals):
    nodes = [TreeNode(v) if v is not None else None for v in vals]
    kids = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(kids, None)
            node.right = next(kids, None)
    return nodes[0] if nodes else None


if __name__ == "__main__":
    sol = Solution()
    assert sol.verticalTraversal(build([3, 9, 20, None, None, 15, 7])) == [[9], [3, 15], [20], [7]]
    assert sol.verticalTraversal(build([1, 2, 3, 4, 5, 6, 7])) == [[4], [2], [1, 5, 6], [3], [7]]
    assert sol.verticalTraversal(build([1, 2, 3, 4, 6, 5, 7])) == [[4], [2], [1, 5, 6], [3], [7]]
    print("OK")
