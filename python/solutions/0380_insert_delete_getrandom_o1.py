"""
A set supporting insert, delete and uniform random pick, all average O(1).
Approach: list for random access plus dict from value to its list index;
deletion swaps the last element into the hole.
Time O(1) average per op, Space O(n).
"""
import random
class RandomizedSet:
    def __init__(self):
        self.vals=[]; self.pos={}
    def insert(self, val: int) -> bool:
        if val in self.pos: return False
        self.pos[val]=len(self.vals); self.vals.append(val); return True
    def remove(self, val: int) -> bool:
        if val not in self.pos: return False
        i=self.pos.pop(val); last=self.vals[-1]
        self.vals[i]=last; self.vals.pop()
        if i < len(self.vals): self.pos[last]=i
        return True
    def getRandom(self) -> int:
        return random.choice(self.vals)
if __name__ == "__main__":
    r=RandomizedSet()
    assert r.insert(1) is True
    assert r.remove(2) is False
    assert r.insert(2) is True
    assert r.getRandom() in (1,2)
    assert r.remove(1) is True
    assert r.insert(2) is False
    assert r.getRandom()==2
    print("OK")
