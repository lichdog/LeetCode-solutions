"""
108. Convert Sorted Array to Binary Search Tree (Easy) - Divide & Conquer
Summary: Build a height-balanced BST from a sorted array.
Approach: Middle element becomes root; recurse on left/right halves.
Complexity: O(n) time, O(log n) recursion space (plus output tree).
"""
from typing import List, Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        def build(lo, hi):
            if lo > hi:
                return None
            mid = (lo + hi) // 2
            return TreeNode(nums[mid], build(lo, mid - 1), build(mid + 1, hi))
        return build(0, len(nums) - 1)

if __name__ == "__main__":
    def inorder(node):
        return [] if node is None else inorder(node.left) + [node.val] + inorder(node.right)
    def height(node):
        return 0 if node is None else 1 + max(height(node.left), height(node.right))
    def balanced(node):
        return node is None or (abs(height(node.left) - height(node.right)) <= 1
                                and balanced(node.left) and balanced(node.right))
    s = Solution()
    for nums in ([-10,-3,0,5,9], [1,3], [1], []):
        tree = s.sortedArrayToBST(nums)
        assert inorder(tree) == nums
        assert balanced(tree)
    print("OK")
