"""
Return a uniformly random node's value from a singly linked list.
Approach: reservoir sampling in one pass, so the list length is never needed.
Time: O(n) per pick. Space: O(1).
"""
import random
from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def __init__(self, head: Optional[ListNode]):
        self.head = head

    def getRandom(self) -> int:
        chosen = self.head.val
        node, seen = self.head.next, 1
        while node:
            seen += 1
            if random.randrange(seen) == 0:
                chosen = node.val
            node = node.next
        return chosen


if __name__ == "__main__":
    sol = Solution(ListNode(1, ListNode(2, ListNode(3))))
    assert all(sol.getRandom() in (1, 2, 3) for _ in range(50))
    print("OK")
