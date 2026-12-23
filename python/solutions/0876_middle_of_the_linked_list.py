"""
Middle node of a linked list (the second middle for even length).
Approach: slow/fast pointers.
Time: O(n). Space: O(1).
"""
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next


class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next; fast = fast.next.next
        return slow


def build(vals):
    head = None
    for v in reversed(vals):
        head = ListNode(v, head)
    return head


def dump(node):
    out = []
    while node:
        out.append(node.val); node = node.next
    return out


if __name__ == "__main__":
    s = Solution()
    assert dump(s.middleNode(build([1,2,3,4,5]))) == [3,4,5]
    assert dump(s.middleNode(build([1,2,3,4,5,6]))) == [4,5,6]
    print("OK")
