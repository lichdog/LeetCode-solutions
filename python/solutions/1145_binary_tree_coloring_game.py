"""
First player colours node x red, second colours any other node blue, then
they alternately colour an uncoloured neighbour of their own colour.
Can the second player claim more nodes than the first?
Approach: the second player picks a neighbour of x, claiming that whole
side; they win iff the left subtree, right subtree, or the rest of the
tree above x has size greater than n/2.
Time: O(n). Space: O(h).
"""
from collections import deque
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(vals):
    if not vals:
        return None
    root = TreeNode(vals[0])
    q = deque([root])
    i = 1
    while q and i < len(vals):
        node = q.popleft()
        if i < len(vals) and vals[i] is not None:
            node.left = TreeNode(vals[i])
            q.append(node.left)
        i += 1
        if i < len(vals) and vals[i] is not None:
            node.right = TreeNode(vals[i])
            q.append(node.right)
        i += 1
    return root


class Solution:
    def btreeGameWinningMove(self, root: Optional[TreeNode], n: int,
                             x: int) -> bool:
        sides = [0, 0]

        def dfs(node):
            if node is None:
                return 0
            left = dfs(node.left)
            right = dfs(node.right)
            if node.val == x:
                sides[0], sides[1] = left, right
            return 1 + left + right

        dfs(root)
        left, right = sides
        return max(left, right, n - left - right - 1) > n // 2


if __name__ == "__main__":
    sol = Solution()
    assert sol.btreeGameWinningMove(
        build_tree([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]), 11, 3) is True
    assert sol.btreeGameWinningMove(build_tree([1, 2, 3]), 3, 1) is False
    print("OK")
