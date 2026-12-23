"""
Split list into k consecutive parts differing in size by at most one.
Approach: count length, cut after base or base+1 nodes per part.
Time: O(n). Space: O(k).
"""
from typing import List, Optional
class ListNode:
    def __init__(self,val=0,next=None): self.val,self.next=val,next
def build(v):
    head=cur=ListNode()
    for x in v: cur.next=ListNode(x); cur=cur.next
    return head.next
def vals(n):
    out=[]
    while n: out.append(n.val); n=n.next
    return out
class Solution:
    def splitListToParts(self, head: Optional[ListNode], k: int) -> List[Optional[ListNode]]:
        n=0; cur=head
        while cur: n+=1; cur=cur.next
        base,extra=divmod(n,k); parts=[]; cur=head
        for i in range(k):
            parts.append(cur); size=base+(1 if i<extra else 0)
            for _ in range(size-1):
                if cur: cur=cur.next
            if cur: cur.next,cur=None,cur.next
        return parts
if __name__=="__main__":
    s=Solution()
    assert [vals(p) for p in s.splitListToParts(build([1,2,3]),5)]==[[1],[2],[3],[],[]]
    assert [vals(p) for p in s.splitListToParts(build(list(range(1,11))),3)]==[[1,2,3,4],[5,6,7],[8,9,10]]
    print("OK")
