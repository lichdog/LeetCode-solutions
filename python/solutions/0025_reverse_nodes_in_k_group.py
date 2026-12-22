"""
Reverse the list in consecutive blocks of k nodes; a final short block
keeps its original order.

Approach: For each block, first probe k nodes ahead to confirm the block
is full, then reverse it with the standard three-pointer walk and splice
it back between the previous block tail and the remainder.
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
    def reverseKGroup(self, head, k):
        dummy = ListNode(0, head)
        prev_tail = dummy
        while True:
            probe = prev_tail
            for _ in range(k):
                probe = probe.next
                if probe is None:
                    return dummy.next
            block_head = prev_tail.next
            cur, reversed_head = block_head, probe.next
            for _ in range(k):
                nxt = cur.next
                cur.next = reversed_head
                reversed_head = cur
                cur = nxt
            prev_tail.next = reversed_head
            prev_tail = block_head


if __name__ == "__main__":
    s = Solution()
    assert list_vals(s.reverseKGroup(build_list([1, 2, 3, 4, 5]), 2)) == [2, 1, 4, 3, 5]
    assert list_vals(s.reverseKGroup(build_list([1, 2, 3, 4, 5]), 3)) == [3, 2, 1, 4, 5]
    print("OK")
