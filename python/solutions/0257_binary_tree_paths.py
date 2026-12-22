"""
Every root-to-leaf path in a binary tree, as arrow-joined values.
Approach: depth-first walk carrying the path so far, recording it
at each leaf.
Time: O(n * h) for copying paths. Space: O(h) extra.
"""
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def binaryTreePaths(self, root: Optional[TreeNode]) -> List[str]:
        paths = []

        def walk(node, path):
            if node is None:
                return
            path.append(str(node.val))
            if node.left is None and node.right is None:
                paths.append("->".join(path))
            else:
                walk(node.left, path)
                walk(node.right, path)
            path.pop()

        walk(root, [])
        return paths


if __name__ == "__main__":
    sol = Solution()
    # [1,2,3,null,5]
    root = TreeNode(1, TreeNode(2, None, TreeNode(5)), TreeNode(3))
    assert sorted(sol.binaryTreePaths(root)) == ["1->2->5", "1->3"]
    assert sol.binaryTreePaths(TreeNode(1)) == ["1"]
    print("OK")
