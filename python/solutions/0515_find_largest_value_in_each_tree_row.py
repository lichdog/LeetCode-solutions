"""
Summary: Return the largest value on each level of a binary tree.
Approach: Breadth-first search, taking the maximum of each level.
Time: O(n). Space: O(n).
"""
from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def largestValues(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        ans, queue = [], deque([root])
        while queue:
            level = [queue.popleft() for _ in range(len(queue))]
            ans.append(max(node.val for node in level))
            for node in level:
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return ans


if __name__ == "__main__":
    s = Solution()
    tree = TreeNode(1, TreeNode(3, TreeNode(5), TreeNode(3)),
                    TreeNode(2, None, TreeNode(9)))
    assert s.largestValues(tree) == [1, 3, 9]
    assert s.largestValues(TreeNode(1, TreeNode(2), TreeNode(3))) == [1, 3]
    print("OK")
