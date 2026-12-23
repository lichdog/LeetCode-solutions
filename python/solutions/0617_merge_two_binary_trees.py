"""
Summary: Overlay two binary trees, summing values where both have a node.
Approach: Recurse on matching children; a missing side yields the other
subtree.
Time: O(min(n, m)) new nodes visited. Space: O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def mergeTrees(self, root1: Optional[TreeNode],
                   root2: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root1:
            return root2
        if not root2:
            return root1
        return TreeNode(root1.val + root2.val,
                        self.mergeTrees(root1.left, root2.left),
                        self.mergeTrees(root1.right, root2.right))


if __name__ == "__main__":
    s = Solution()

    def level(root):
        out, queue = [], [root]
        while queue:
            node = queue.pop(0)
            if node:
                out.append(node.val)
                queue += [node.left, node.right]
            else:
                out.append(None)
        while out and out[-1] is None:
            out.pop()
        return out

    t1 = TreeNode(1, TreeNode(3, TreeNode(5)), TreeNode(2))
    t2 = TreeNode(2, TreeNode(1, None, TreeNode(4)),
                  TreeNode(3, None, TreeNode(7)))
    assert level(s.mergeTrees(t1, t2)) == [3, 4, 5, 5, 4, None, 7]
    assert level(s.mergeTrees(TreeNode(1), TreeNode(1, TreeNode(2)))) == [2, 2]
    print("OK")
