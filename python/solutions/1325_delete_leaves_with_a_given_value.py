"""
Repeatedly delete leaf nodes whose value equals target.
Approach: post-order recursion; a node becomes deletable once its children
are gone and its own value matches.
Time: O(n). Space: O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def removeLeafNodes(self, root: Optional[TreeNode], target: int) -> Optional[TreeNode]:
        if not root:
            return None
        root.left = self.removeLeafNodes(root.left, target)
        root.right = self.removeLeafNodes(root.right, target)
        if not root.left and not root.right and root.val == target:
            return None
        return root


def _vals(root):
    out, q = [], [root]
    while q:
        node = q.pop(0)
        if node is None:
            out.append(None)
        else:
            out.append(node.val)
            q += [node.left, node.right]
    while out and out[-1] is None:
        out.pop()
    return out


if __name__ == "__main__":
    s = Solution()
    r = TreeNode(1, TreeNode(2, TreeNode(2), None), TreeNode(3, TreeNode(2), TreeNode(4)))
    assert _vals(s.removeLeafNodes(r, 2)) == [1, None, 3, None, 4]
    r = TreeNode(1, TreeNode(3, TreeNode(3), TreeNode(2)), TreeNode(3))
    assert _vals(s.removeLeafNodes(r, 3)) == [1, 3, None, None, 2]
    assert _vals(s.removeLeafNodes(TreeNode(1, TreeNode(2, None, TreeNode(2)), TreeNode(2)), 2)) == [1]
    print("OK")
