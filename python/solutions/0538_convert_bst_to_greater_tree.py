"""
Summary: Convert a BST so each node holds its original value plus all values
greater than it.
Approach: Reverse inorder traversal visits values descending; keep a running
sum and rewrite each node with it.
Time: O(n). Space: O(h).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def convertBST(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        running = 0

        def dfs(node):
            nonlocal running
            if not node:
                return
            dfs(node.right)
            running += node.val
            node.val = running
            dfs(node.left)

        dfs(root)
        return root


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

    tree = TreeNode(4, TreeNode(1, TreeNode(0), TreeNode(2, None, TreeNode(3))),
                    TreeNode(6, TreeNode(5), TreeNode(7, None, TreeNode(8))))
    assert level(s.convertBST(tree)) == [30, 36, 21, 36, 35, 26, 15, None, None,
                                          None, 33, None, None, None, 8]
    assert level(s.convertBST(TreeNode(0, None, TreeNode(1)))) == [1, None, 1]
    print("OK")
