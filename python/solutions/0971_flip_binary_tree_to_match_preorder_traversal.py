"""
Flip values (nodes whose children are swapped) so preorder traversal equals the voyage, or [-1].
Approach: walk the tree in preorder against the voyage index, swapping children when the left child does not match next.
Time: O(n). Space: O(h).
"""
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def flipMatchVoyage(self, root: Optional[TreeNode], voyage: List[int]) -> List[int]:
        flips = []
        self.i = 0

        def dfs(node):
            if node is None:
                return True
            if node.val != voyage[self.i]:
                return False
            self.i += 1
            if node.left and self.i < len(voyage) and node.left.val != voyage[self.i]:
                flips.append(node.val)
                node.left, node.right = node.right, node.left
            return dfs(node.left) and dfs(node.right)

        return flips if dfs(root) else [-1]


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
    assert sol.flipMatchVoyage(build([1, 2]), [2, 1]) == [-1]
    assert sol.flipMatchVoyage(build([1, 2, 3]), [1, 3, 2]) == [1]
    assert sol.flipMatchVoyage(build([1, 2, 3]), [1, 2, 3]) == []
    print("OK")
