"""
Lowest common ancestor of two nodes in a binary search tree.
Approach: walk down from the root; go left or right while both
targets lie on that side, otherwise the current node is the split.
Time: O(h). Space: O(1).
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode,
                             q: TreeNode) -> TreeNode:
        node = root
        while node is not None:
            if p.val < node.val and q.val < node.val:
                node = node.left
            elif p.val > node.val and q.val > node.val:
                node = node.right
            else:
                return node
        return None


if __name__ == "__main__":
    sol = Solution()
    # Tree [6,2,8,0,4,7,9,null,null,3,5]
    n3, n5 = TreeNode(3), TreeNode(5)
    n4 = TreeNode(4, n3, n5)
    n2 = TreeNode(2, TreeNode(0), n4)
    n8 = TreeNode(8, TreeNode(7), TreeNode(9))
    root = TreeNode(6, n2, n8)
    assert sol.lowestCommonAncestor(root, n2, n8).val == 6
    assert sol.lowestCommonAncestor(root, n2, n4).val == 2
    # Tree [2,1]
    n1 = TreeNode(1)
    root2 = TreeNode(2, n1)
    assert sol.lowestCommonAncestor(root2, root2, n1).val == 2
    print("OK")
