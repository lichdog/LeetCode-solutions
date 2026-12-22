"""
Reorder so all nodes with value < x come before nodes with value >= x,
preserving the original relative order within each part.

Approach: Append each node to one of two chains (small / large) in scan
order, terminate the large chain, then join small tail to large head.
Complexity: O(n) time, O(1) extra space.
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def build_list(vals):
    dummy = ListNode()
    cur = dummy
    for v in vals:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def list_vals(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


class Solution:
    def partition(self, head, x):
        small_dummy = ListNode()
        large_dummy = ListNode()
        small, large = small_dummy, large_dummy
        cur = head
        while cur:
            nxt = cur.next
            cur.next = None
            if cur.val < x:
                small.next = cur
                small = cur
            else:
                large.next = cur
                large = cur
            cur = nxt
        small.next = large_dummy.next
        return small_dummy.next


if __name__ == "__main__":
    s = Solution()
    assert list_vals(s.partition(build_list([1, 4, 3, 2, 5, 2]), 3)) == [1, 2, 2, 4, 3, 5]
    assert list_vals(s.partition(build_list([2, 1]), 2)) == [1, 2]
    print("OK")
