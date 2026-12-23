"""
Whether the linked list appears as a downward path in the binary tree.
Approach: try matching the list from every tree node (two nested DFS).
Time: O(n * m) worst case. Space: O(h + m).
"""
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Solution:
    def isSubPath(self, head: Optional[ListNode], root: Optional[TreeNode]) -> bool:
        def match(node, lst):
            if lst is None:
                return True
            if node is None or node.val != lst.val:
                return False
            return match(node.left, lst.next) or match(node.right, lst.next)
        if root is None:
            return False
        return match(root, head) or self.isSubPath(head, root.left) or self.isSubPath(head, root.right)


def _list(vals):
    head = None
    for v in reversed(vals):
        head = ListNode(v, head)
    return head


if __name__ == "__main__":
    s = Solution()
    # tree [1,4,4,null,2,2,null,1,null,6,8,null,null,null,null,1,3]
    tree = TreeNode(1, TreeNode(4, None, TreeNode(2, TreeNode(1))),
                    TreeNode(4, TreeNode(2, TreeNode(6), TreeNode(8, TreeNode(1), TreeNode(3)))))
    assert s.isSubPath(_list([4, 2, 8]), tree) is True
    assert s.isSubPath(_list([1, 4, 2, 6]), tree) is True
    assert s.isSubPath(_list([1, 4, 2, 6, 8]), tree) is False
    print("OK")
