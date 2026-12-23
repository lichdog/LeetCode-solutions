"""
A multiset supporting insert, delete of one copy, and uniform random choice,
all in average constant time.
Approach: store values in a list plus, per value, the set of its indices;
deletion swaps the last element into the hole and fixes its index set.
Time: O(1) average per operation. Space: O(n).
"""
import random
from collections import defaultdict


class RandomizedCollection:
    def __init__(self):
        self.values = []
        self.positions = defaultdict(set)

    def insert(self, val: int) -> bool:
        is_new = not self.positions[val]
        self.positions[val].add(len(self.values))
        self.values.append(val)
        return is_new

    def remove(self, val: int) -> bool:
        if not self.positions[val]:
            return False
        idx = self.positions[val].pop()
        last = self.values[-1]
        self.values[idx] = last
        self.positions[last].discard(len(self.values) - 1)
        if idx != len(self.values) - 1:
            self.positions[last].add(idx)
        self.values.pop()
        return True

    def getRandom(self) -> int:
        return random.choice(self.values)


if __name__ == "__main__":
    rc = RandomizedCollection()
    assert rc.insert(1) is True
    assert rc.insert(1) is False
    assert rc.insert(2) is True
    assert rc.getRandom() in (1, 2)
    assert rc.remove(1) is True
    assert rc.getRandom() in (1, 2)
    assert rc.remove(2) is True
    assert rc.getRandom() == 1
    assert rc.remove(2) is False
    print("OK")
