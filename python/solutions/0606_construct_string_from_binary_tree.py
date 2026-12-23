"""
Summary: Serialise a binary tree as value(left)(right), omitting empty right
parentheses but keeping empty left ones when a right child exists.
Approach: Recursive formatting following exactly those omission rules.
Time: O(n). Space: O(n).
"""
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def tree2str(self, root: Optional[TreeNode]) -> str:
        if not root:
            return ""
        if not root.left and not root.right:
            return str(root.val)
        if not root.right:
            return f"{root.val}({self.tree2str(root.left)})"
        return (f"{root.val}({self.tree2str(root.left)})"
                f"({self.tree2str(root.right)})")


if __name__ == "__main__":
    s = Solution()
    assert s.tree2str(TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3))) ==         "1(2(4))(3)"
    assert s.tree2str(TreeNode(1, TreeNode(2, None, TreeNode(4)),
                               TreeNode(3))) == "1(2()(4))(3)"
    print("OK")
