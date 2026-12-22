"""
Build every structurally distinct BST holding the values 1..n.
Approach: for each choice of root, combine every left subtree with every right subtree recursively.
Time: O(n * Catalan(n)). Space: O(n) besides output.
"""
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def tree_vals(root):
    from collections import deque
    if not root:
        return []
    out, q = [], deque([root])
    while q:
        node = q.popleft()
        if node is None:
            out.append(None)
        else:
            out.append(node.val)
            q.append(node.left)
            q.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out


class Solution:
    def generateTrees(self, n: int) -> List[Optional[TreeNode]]:
        def build(lo, hi):
            if lo > hi:
                return [None]
            trees = []
            for root_val in range(lo, hi + 1):
                for left in build(lo, root_val - 1):
                    for right in build(root_val + 1, hi):
                        trees.append(TreeNode(root_val, left, right))
            return trees

        return build(1, n)


if __name__ == "__main__":
    sol = Solution()
    got = sorted(tree_vals(t) for t in sol.generateTrees(3))
    expected = sorted([[1, None, 2, None, 3], [1, None, 3, 2], [2, 1, 3], [3, 1, None, None, 2], [3, 2, None, 1]])
    assert got == expected
    assert [tree_vals(t) for t in sol.generateTrees(1)] == [[1]]
    print("OK")
