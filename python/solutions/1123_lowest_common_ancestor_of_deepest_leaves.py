"""
Return the lowest common ancestor of all the deepest leaves of a tree.
Approach: one DFS returning (height, lca) per subtree; the side with the
greater height supplies the answer, and equal heights make the current
node the answer.
Time: O(n). Space: O(h).
"""
from collections import deque
from typing import Optional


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
    def lcaDeepestLeaves(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        def dfs(node):
            if node is None:
                return 0, None
            lh, lca_l = dfs(node.left)
            rh, lca_r = dfs(node.right)
            if lh == rh:
                return lh + 1, node
            return (lh + 1, lca_l) if lh > rh else (rh + 1, lca_r)

        return dfs(root)[1]


if __name__ == "__main__":
    sol = Solution()
    assert tree_vals(sol.lcaDeepestLeaves(build_tree(
        [3, 5, 1, 6, 2, 0, 8, None, None, 7, 4]))) == [2, 7, 4]
    assert tree_vals(sol.lcaDeepestLeaves(build_tree([1]))) == [1]
    assert tree_vals(sol.lcaDeepestLeaves(build_tree(
        [0, 1, 3, None, 2]))) == [2]
    print("OK")
