"""
Design a skiplist supporting search, add, and erase of one occurrence,
each expected logarithmic.
Approach: layered linked lists; each new node gets a random height,
search descends from the top layer moving right while the next value is
smaller, and add/erase splice through the recorded predecessors.
Time: O(log n) expected per operation. Space: O(n).
"""
import random


class _Node:
    __slots__ = ("val", "next")

    def __init__(self, val, level):
        self.val = val
        self.next = [None] * (level + 1)


class Skiplist:
    MAX_LEVEL = 16

    def __init__(self):
        self.head = _Node(-1, self.MAX_LEVEL)
        self.level = 0

    def _predecessors(self, target):
        preds = [None] * (self.MAX_LEVEL + 1)
        node = self.head
        for lvl in range(self.MAX_LEVEL, -1, -1):
            while node.next[lvl] and node.next[lvl].val < target:
                node = node.next[lvl]
            preds[lvl] = node
        return preds

    def search(self, target: int) -> bool:
        preds = self._predecessors(target)
        node = preds[0].next[0]
        return node is not None and node.val == target

    def add(self, num: int) -> None:
        preds = self._predecessors(num)
        level = 0
        while level < self.MAX_LEVEL and random.random() < 0.5:
            level += 1
        node = _Node(num, level)
        for lvl in range(level + 1):
            node.next[lvl] = preds[lvl].next[lvl]
            preds[lvl].next[lvl] = node

    def erase(self, num: int) -> bool:
        preds = self._predecessors(num)
        node = preds[0].next[0]
        if node is None or node.val != num:
            return False
        for lvl in range(len(node.next)):
            if preds[lvl].next[lvl] is node:
                preds[lvl].next[lvl] = node.next[lvl]
        return True


if __name__ == "__main__":
    skiplist = Skiplist()
    skiplist.add(1)
    skiplist.add(2)
    skiplist.add(3)
    assert skiplist.search(0) is False
    skiplist.add(4)
    assert skiplist.search(1) is True
    assert skiplist.erase(0) is False
    assert skiplist.erase(1) is True
    assert skiplist.search(1) is False
    print("OK")
