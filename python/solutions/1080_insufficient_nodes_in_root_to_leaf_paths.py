"""
Delete every node that lies on no root-to-leaf path with sum at least limit.
Approach: post-order; a leaf survives if its path sum reaches the limit, an inner node if any child survives.
Time: O(n). Space: O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def sufficientSubset(self, root: Optional[TreeNode], limit: int) -> Optional[TreeNode]:
        def dfs(node, path_sum):
            if node is None:
                return None
            path_sum += node.val
            if node.left is None and node.right is None:
                return node if path_sum >= limit else None
            node.left = dfs(node.left, path_sum)
            node.right = dfs(node.right, path_sum)
            return node if (node.left or node.right) else None

        return dfs(root, 0)


def build(vals):
    nodes = [TreeNode(v) if v is not None else None for v in vals]
    kids = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(kids, None)
            node.right = next(kids, None)
    return nodes[0] if nodes else None


def dump(root):
    if root is None:
        return []
    out, queue = [], [root]
    while queue:
        node = queue.pop(0)
        out.append(node.val if node else None)
        if node:
            queue.extend([node.left, node.right])
    while out and out[-1] is None:
        out.pop()
    return out


if __name__ == "__main__":
    sol = Solution()
    assert dump(sol.sufficientSubset(build([1, 2, 3, 4, -99, -99, 7, 8, 9, -99, -99, 12, 13, -99, 14]), 1)) == [1, 2, 3, 4, None, None, 7, 8, 9, None, 14]
    assert dump(sol.sufficientSubset(build([5, 4, 8, 11, None, 17, 4, 7, 1, None, None, 5, 3]), 22)) == [5, 4, 8, 11, None, 17, 4, 7, None, None, None, 5]
    assert dump(sol.sufficientSubset(build([1, 2, -3, -5, None, 4, None]), -1)) == [1, None, -3, 4]
    print("OK")
