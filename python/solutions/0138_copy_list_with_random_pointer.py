"""
Deep-copy a linked list whose nodes also have a random pointer to
any node in the list (or None).
Approach: interleave each copy directly after its original, wire the
copies' random pointers through the originals (copy.random =
original.random.next), then unweave the two lists.
Time: O(n). Space: O(1) besides the copies themselves.
"""
from typing import Optional


class Node:
    def __init__(self, x: int, next: "Node" = None, random: "Node" = None):
        self.val = int(x)
        self.next = next
        self.random = random


class Solution:
    def copyRandomList(self, head: Optional[Node]) -> Optional[Node]:
        if head is None:
            return None
        node = head
        while node is not None:
            node.next = Node(node.val, node.next)
            node = node.next.next
        node = head
        while node is not None:
            if node.random is not None:
                node.next.random = node.random.next
            node = node.next.next
        copy_head = head.next
        node = head
        while node is not None:
            copy = node.next
            node.next = copy.next
            copy.next = copy.next.next if copy.next is not None else None
            node = node.next
        return copy_head


def _build(pairs):
    nodes = [Node(v) for v, _ in pairs]
    for i, (_, rand_idx) in enumerate(pairs):
        if i + 1 < len(nodes):
            nodes[i].next = nodes[i + 1]
        if rand_idx is not None:
            nodes[i].random = nodes[rand_idx]
    return nodes[0] if nodes else None


def _serialize(head):
    index = {}
    node, i = head, 0
    while node is not None:
        index[id(node)] = i
        node, i = node.next, i + 1
    out = []
    node = head
    while node is not None:
        out.append([node.val,
                    index[id(node.random)] if node.random else None])
        node = node.next
    return out


if __name__ == "__main__":
    sol = Solution()
    cases = [
        [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]],
        [[1, 1], [2, 1]],
        [[3, None], [3, 0], [3, None]],
    ]
    for pairs in cases:
        original = _build(pairs)
        copied = sol.copyRandomList(original)
        assert _serialize(copied) == pairs
        assert _serialize(original) == pairs  # original left intact
        assert copied is not original
    print("OK")
