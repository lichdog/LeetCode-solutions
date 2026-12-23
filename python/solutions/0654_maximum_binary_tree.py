"""
Build tree whose root is array maximum, recursively on each side.
Approach: Cartesian tree with monotone decreasing stack in one pass.
Time: O(n). Space: O(n).
"""
from collections import deque
from typing import List, Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def vals(root):
    out=[]; q=deque([root])
    while q:
        n=q.popleft()
        if n is None: out.append(None)
        else: out.append(n.val); q += [n.left, n.right]
    while out and out[-1] is None: out.pop()
    return out

class Solution:
    def constructMaximumBinaryTree(self, nums: List[int]) -> Optional[TreeNode]:
        stack=[]
        for x in nums:
            node=TreeNode(x); last=None
            while stack and stack[-1].val < x: last=stack.pop()
            node.left=last
            if stack: stack[-1].right=node
            stack.append(node)
        return stack[0] if stack else None

if __name__=="__main__":
    s=Solution()
    assert vals(s.constructMaximumBinaryTree([3,2,1,6,0,5]))==[6,3,5,None,2,0,None,None,1]
    assert vals(s.constructMaximumBinaryTree([3,2,1]))==[3,None,2,None,1]
    print("OK")
