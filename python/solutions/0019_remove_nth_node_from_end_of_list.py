"""
Delete the n-th node counting from the end of the list and return the head.

Approach: Advance a lead pointer n steps from a dummy head, then move both
pointers together; when the lead reaches the end, the trailing pointer sits
just before the node to unlink.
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
    def removeNthFromEnd(self, head, n):
        dummy = ListNode(0, head)
        lead = dummy
        for _ in range(n):
            lead = lead.next
        trail = dummy
        while lead.next:
            lead = lead.next
            trail = trail.next
        trail.next = trail.next.next
        return dummy.next


if __name__ == "__main__":
    s = Solution()
    assert list_vals(s.removeNthFromEnd(build_list([1, 2, 3, 4, 5]), 2)) == [1, 2, 3, 5]
    assert list_vals(s.removeNthFromEnd(build_list([1]), 1)) == []
    assert list_vals(s.removeNthFromEnd(build_list([1, 2]), 1)) == [1]
    print("OK")
