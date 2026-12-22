"""
Reverse the nodes between positions left and right (1-indexed) in a singly
linked list, leaving the rest untouched.

Approach: Walk to the node just before the segment, then repeatedly move
the node after the segment head to the front of the segment (head
insertion), which reverses it in place without extra storage.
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
    def reverseBetween(self, head, left, right):
        dummy = ListNode(0, head)
        prev = dummy
        for _ in range(left - 1):
            prev = prev.next
        cur = prev.next
        for _ in range(right - left):
            nxt = cur.next
            cur.next = nxt.next
            nxt.next = prev.next
            prev.next = nxt
        return dummy.next


if __name__ == "__main__":
    s = Solution()
    assert list_vals(s.reverseBetween(build_list([1, 2, 3, 4, 5]), 2, 4)) == [1, 4, 3, 2, 5]
    assert list_vals(s.reverseBetween(build_list([5]), 1, 1)) == [5]
    print("OK")
