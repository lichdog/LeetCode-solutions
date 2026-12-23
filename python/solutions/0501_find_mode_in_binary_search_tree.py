"""
Summary: Return every value occurring most often in a BST (duplicates allowed).
Approach: Inorder traversal visits values in sorted order, so track the current
run length and keep values whose run ties or beats the best run seen.
Time: O(n). Space: O(h) recursion, excluding output.
"""
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def findMode(self, root: Optional[TreeNode]) -> List[int]:
        modes, prev, run, best = [], None, 0, 0

        def inorder(node):
            nonlocal prev, run, best, modes
            if not node:
                return
            inorder(node.left)
            run = run + 1 if node.val == prev else 1
            prev = node.val
            if run > best:
                best, modes = run, [node.val]
            elif run == best:
                modes.append(node.val)
            inorder(node.right)

        inorder(root)
        return modes


if __name__ == "__main__":
    s = Solution()
    assert s.findMode(TreeNode(1, None, TreeNode(2, TreeNode(2)))) == [2]
    assert s.findMode(TreeNode(0)) == [0]
    print("OK")
