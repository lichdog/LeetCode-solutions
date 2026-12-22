"""
Design a cache with fixed capacity: get returns -1 on a miss, put inserts
or updates, and inserting beyond capacity evicts the least recently used
key. Both operations must be O(1).

Approach: A hash map from key to node plus a doubly linked list ordered
from least to most recently used, bracketed by sentinel head/tail nodes.
Touching a key unlinks its node and re-links it just before the tail;
eviction removes the node just after the head.
Complexity: O(1) time per operation, O(capacity) space.
"""


class _Node:
    __slots__ = ("key", "val", "prev", "next")

    def __init__(self, key=0, val=0):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.map = {}
        self.head = _Node()  # sentinel: next is least recently used
        self.tail = _Node()  # sentinel: prev is most recently used
        self.head.next = self.tail
        self.tail.prev = self.head

    def _unlink(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _push_recent(self, node):
        last = self.tail.prev
        last.next = node
        node.prev = last
        node.next = self.tail
        self.tail.prev = node

    def get(self, key):
        node = self.map.get(key)
        if node is None:
            return -1
        self._unlink(node)
        self._push_recent(node)
        return node.val

    def put(self, key, value):
        node = self.map.get(key)
        if node is not None:
            node.val = value
            self._unlink(node)
            self._push_recent(node)
            return
        if len(self.map) >= self.capacity:
            lru = self.head.next
            self._unlink(lru)
            del self.map[lru.key]
        node = _Node(key, value)
        self.map[key] = node
        self._push_recent(node)


if __name__ == "__main__":
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1
    cache.put(3, 3)          # evicts key 2
    assert cache.get(2) == -1
    cache.put(4, 4)          # evicts key 1
    assert cache.get(1) == -1
    assert cache.get(3) == 3
    assert cache.get(4) == 4
    print("OK")
