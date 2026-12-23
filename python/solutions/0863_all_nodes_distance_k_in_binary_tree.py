"""
Values of nodes exactly distance k from a target node in a binary tree.
Approach: build a parent map, then BFS from the target treating the tree
as undirected.
Time: O(n). Space: O(n).
"""
from typing import List, Optional
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode,
                  k: int) -> List[int]:
        parent = {}
        stack = [root]
        while stack:
            u = stack.pop()
            for v in (u.left, u.right):
                if v:
                    parent[v] = u; stack.append(v)
        seen = {target}; q = deque([(target, 0)]); ans = []
        while q:
            u, d = q.popleft()
            if d == k:
                ans.append(u.val); continue
            for v in (u.left, u.right, parent.get(u)):
                if v and v not in seen:
                    seen.add(v); q.append((v, d+1))
        return ans


if __name__ == "__main__":
    s = Solution()
    n7, n4 = TreeNode(7), TreeNode(4)
    n2 = TreeNode(2, n7, n4)
    n5 = TreeNode(5, TreeNode(6), n2)
    root = TreeNode(3, n5, TreeNode(1, TreeNode(0), TreeNode(8)))
    assert sorted(s.distanceK(root, n5, 2)) == [1, 4, 7]
    single = TreeNode(1)
    assert s.distanceK(single, single, 3) == []
    print("OK")
