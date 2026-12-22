"""
Rotate the list to the right by k places (the last k nodes move to front).

Approach: Measure the length, reduce k modulo it, join tail to head to form
a ring, then walk to the new tail and break the ring there.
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
    def rotateRight(self, head, k):
        if not head or not head.next or k == 0:
            return head
        length, tail = 1, head
        while tail.next:
            tail = tail.next
            length += 1
        k %= length
        if k == 0:
            return head
        tail.next = head
        new_tail = head
        for _ in range(length - k - 1):
            new_tail = new_tail.next
        new_head = new_tail.next
        new_tail.next = None
        return new_head


if __name__ == "__main__":
    s = Solution()
    assert list_vals(s.rotateRight(build_list([1, 2, 3, 4, 5]), 2)) == [4, 5, 1, 2, 3]
    assert list_vals(s.rotateRight(build_list([0, 1, 2]), 4)) == [2, 0, 1]
    print("OK")
