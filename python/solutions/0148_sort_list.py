"""
148. Sort List (Medium) - Divide & Conquer
Summary: Sort a singly linked list in O(n log n).
Approach: Merge sort: split at midpoint via slow/fast pointers,
recursively sort halves, merge two sorted lists with a dummy head.
Complexity: O(n log n) time, O(log n) recursion space.
"""
from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None or head.next is None:
            return head
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        right = slow.next
        slow.next = None
        return self._merge(self.sortList(head), self.sortList(right))

    def _merge(self, a, b):
        dummy = tail = ListNode()
        while a and b:
            if a.val <= b.val:
                tail.next, a = a, a.next
            else:
                tail.next, b = b, b.next
            tail = tail.next
        tail.next = a or b
        return dummy.next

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
    assert dump(s.sortList(build([4,2,1,3]))) == [1,2,3,4]
    assert dump(s.sortList(build([-1,5,3,4,0]))) == [-1,0,3,4,5]
    assert dump(s.sortList(build([]))) == []
    print("OK")
