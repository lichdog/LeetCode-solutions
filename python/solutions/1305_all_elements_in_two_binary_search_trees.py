"""
All values from two BSTs, in ascending order.
Approach: inorder-traverse each tree (sorted), then merge like merge sort.
Time: O(n + m). Space: O(n + m).
"""
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def getAllElements(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> List[int]:
        def inorder(node, acc):
            if node:
                inorder(node.left, acc)
                acc.append(node.val)
                inorder(node.right, acc)
            return acc
        a, b = inorder(root1, []), inorder(root2, [])
        out, i, j = [], 0, 0
        while i < len(a) and j < len(b):
            if a[i] <= b[j]:
                out.append(a[i]); i += 1
            else:
                out.append(b[j]); j += 1
        return out + a[i:] + b[j:]


if __name__ == "__main__":
    s = Solution()
    t1 = TreeNode(2, TreeNode(1), TreeNode(4))
    t2 = TreeNode(1, TreeNode(0), TreeNode(3))
    assert s.getAllElements(t1, t2) == [0, 1, 1, 2, 3, 4]
    assert s.getAllElements(TreeNode(1, None, TreeNode(8)), TreeNode(8, TreeNode(1))) == [1, 1, 8, 8]
    print("OK")
