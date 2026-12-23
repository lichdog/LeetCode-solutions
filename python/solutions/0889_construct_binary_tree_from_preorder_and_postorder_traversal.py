"""
Build a binary tree from its preorder and postorder traversals (any
valid tree).
Approach: root is preorder's first value; the next preorder value is
the left subtree root, whose position in postorder splits the ranges.
Time: O(n). Space: O(n).
"""
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def constructFromPrePost(self, preorder: List[int],
                             postorder: List[int]) -> Optional[TreeNode]:
        pos = {v: i for i, v in enumerate(postorder)}

        def build(pre_lo, pre_hi, post_lo):
            if pre_lo > pre_hi:
                return None
            root = TreeNode(preorder[pre_lo])
            if pre_lo == pre_hi:
                return root
            left_size = pos[preorder[pre_lo+1]] - post_lo + 1
            root.left = build(pre_lo+1, pre_lo+left_size, post_lo)
            root.right = build(pre_lo+left_size+1, pre_hi,
                               post_lo+left_size)
            return root
        return build(0, len(preorder)-1, 0)


def traversals(root):
    if root is None:
        return [], []
    lp, lq = traversals(root.left)
    rp, rq = traversals(root.right)
    return [root.val]+lp+rp, lq+rq+[root.val]


if __name__ == "__main__":
    s = Solution()
    pre = [1,2,4,5,3,6,7]; post = [4,5,2,6,7,3,1]
    assert traversals(s.constructFromPrePost(pre, post)) == (pre, post)
    assert traversals(s.constructFromPrePost([1], [1])) == ([1], [1])
    print("OK")
