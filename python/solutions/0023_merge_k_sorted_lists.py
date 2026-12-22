"""
23. Merge k Sorted Lists (Hard) - Divide & Conquer
Summary: Merge k sorted linked lists into one sorted list.
Approach: Pairwise divide-and-conquer merging (like merge sort over
the list of heads), each level touches every node once.
Complexity: O(N log k) time, O(log k) recursion space.
"""
from typing import List, Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None
        def merge(a, b):
            dummy = tail = ListNode()
            while a and b:
                if a.val <= b.val:
                    tail.next, a = a, a.next
                else:
                    tail.next, b = b, b.next
                tail = tail.next
            tail.next = a or b
            return dummy.next
        def solve(lo, hi):
            if lo == hi:
                return lists[lo]
            mid = (lo + hi) // 2
            return merge(solve(lo, mid), solve(mid + 1, hi))
        return solve(0, len(lists) - 1)

if __name__ == "__main__":
    def build(vals):
        dummy = tail = ListNode()
        for v in vals:
            tail.next = tail = ListNode(v)
        return dummy.next
    def dump(node):
        out = []
        while node:
            out.append(node.val)
            node = node.next
        return out
    s = Solution()
    assert dump(s.mergeKLists([build([1,4,5]), build([1,3,4]),
                               build([2,6])])) == [1,1,2,3,4,4,5,6]
    assert s.mergeKLists([]) is None
    assert s.mergeKLists([None]) is None
    print("OK")
