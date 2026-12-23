"""
Summary: Return all subtree sums that occur most frequently in a binary tree.
Approach: Post-order DFS returns each subtree sum while counting frequencies;
then keep the sums with the highest count.
Time: O(n). Space: O(n).
"""
from collections import Counter
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def findFrequentTreeSum(self, root: Optional[TreeNode]) -> List[int]:
        counts = Counter()

        def dfs(node):
            if not node:
                return 0
            total = node.val + dfs(node.left) + dfs(node.right)
            counts[total] += 1
            return total

        dfs(root)
        best = max(counts.values())
        return [v for v, c in counts.items() if c == best]


if __name__ == "__main__":
    s = Solution()
    assert sorted(s.findFrequentTreeSum(
        TreeNode(5, TreeNode(2), TreeNode(-3)))) == sorted([2, -3, 4])
    assert s.findFrequentTreeSum(TreeNode(5, TreeNode(2), TreeNode(-5))) == [2]
    print("OK")
