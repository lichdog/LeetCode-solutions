"""
Summary: Return the leftmost value in the deepest row of a binary tree.
Approach: Breadth-first search level by level; the first node of the last
level processed is the answer.
Time: O(n). Space: O(n).
"""
from collections import deque
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def findBottomLeftValue(self, root: Optional[TreeNode]) -> int:
        queue = deque([root])
        ans = root.val
        while queue:
            ans = queue[0].val
            for _ in range(len(queue)):
                node = queue.popleft()
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.findBottomLeftValue(TreeNode(2, TreeNode(1), TreeNode(3))) == 1
    tree = TreeNode(1, TreeNode(2, TreeNode(4)),
                    TreeNode(3, TreeNode(5, TreeNode(7)), TreeNode(6)))
    assert s.findBottomLeftValue(tree) == 7
    print("OK")
