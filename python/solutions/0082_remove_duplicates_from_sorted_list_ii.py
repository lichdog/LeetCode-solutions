"""
From a sorted list, delete every node whose value occurs more than once,
keeping only values that appear exactly once.

Approach: A keeper pointer behind a dummy head inspects each run of equal
values; singleton runs are linked in, longer runs are jumped over entirely.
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
    def deleteDuplicates(self, head):
        dummy = ListNode(0, head)
        keeper = dummy
        cur = head
        while cur:
            run_end = cur
            while run_end.next and run_end.next.val == cur.val:
                run_end = run_end.next
            if run_end is cur:
                keeper.next = cur
                keeper = cur
            cur = run_end.next
        keeper.next = None
        return dummy.next


if __name__ == "__main__":
    s = Solution()
    assert list_vals(s.deleteDuplicates(build_list([1, 2, 3, 3, 4, 4, 5]))) == [1, 2, 5]
    assert list_vals(s.deleteDuplicates(build_list([1, 1, 1, 2, 3]))) == [2, 3]
    print("OK")
