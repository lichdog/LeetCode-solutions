"""
Delete the nodes whose values are listed, and return the roots of the
remaining trees (the forest), in any order.
Approach: post-order recursion returning the surviving node or None;
children of a deleted node that survive become new roots, as does the
overall root if it survives.
Time: O(n). Space: O(h).
"""
from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(vals):
    if not vals:
        return None
    root = TreeNode(vals[0])
    q = deque([root])
    i = 1
    while q and i < len(vals):
        node = q.popleft()
        if i < len(vals) and vals[i] is not None:
            node.left = TreeNode(vals[i])
            q.append(node.left)
        i += 1
        if i < len(vals) and vals[i] is not None:
            node.right = TreeNode(vals[i])
            q.append(node.right)
        i += 1
    return root


def tree_vals(root):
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
    def delNodes(self, root: Optional[TreeNode],
                 to_delete: List[int]) -> List[TreeNode]:
        delete = set(to_delete)
        forest = []

        def dfs(node, is_root):
            if node is None:
                return None
            deleted = node.val in delete
            if is_root and not deleted:
                forest.append(node)
            node.left = dfs(node.left, deleted)
            node.right = dfs(node.right, deleted)
            return None if deleted else node

        dfs(root, True)
        return forest


if __name__ == "__main__":
    sol = Solution()
    got = sorted(tree_vals(t) for t in sol.delNodes(
        build_tree([1, 2, 3, 4, 5, 6, 7]), [3, 5]))
    assert got == sorted([[1, 2, None, 4], [6], [7]])
    got = [tree_vals(t) for t in sol.delNodes(
        build_tree([1, 2, 4, None, 3]), [3])]
    assert got == [[1, 2, 4]]
    print("OK")
