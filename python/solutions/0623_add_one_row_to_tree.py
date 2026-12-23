"""
Summary: Insert a row of new nodes with value val at a given depth; existing
children become children of the new nodes on their original side.
Approach: BFS to the level above the target depth and splice in new nodes;
depth 1 makes a new root.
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
    def addOneRow(self, root: Optional[TreeNode], val: int,
                  depth: int) -> Optional[TreeNode]:
        if depth == 1:
            return TreeNode(val, root)
        queue = deque([root])
        for _ in range(depth - 2):
            for _ in range(len(queue)):
                node = queue.popleft()
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        for node in queue:
            node.left = TreeNode(val, node.left)
            node.right = TreeNode(val, None, node.right)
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

    tree = TreeNode(4, TreeNode(2, TreeNode(3), TreeNode(1)),
                    TreeNode(6, TreeNode(5)))
    assert level(s.addOneRow(tree, 1, 2)) == [4, 1, 1, 2, None, None, 6, 3, 1, 5]
    tree2 = TreeNode(4, TreeNode(2, TreeNode(3), TreeNode(1)))
    assert level(s.addOneRow(tree2, 1, 3)) == [4, 2, None, 1, 1, 3, None,
                                               None, 1]
    print("OK")
