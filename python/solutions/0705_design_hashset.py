"""
Hash set without built-in hash table libraries.
Approach: fixed bucket array with chaining lists.
Time: O(1) average. Space: O(n).
"""
class MyHashSet:
    def __init__(self): self.buckets=[[] for _ in range(1009)]
    def _b(self,key): return self.buckets[key%1009]
    def add(self, key: int) -> None:
        b=self._b(key)
        if key not in b: b.append(key)
    def remove(self, key: int) -> None:
        b=self._b(key)
        if key in b: b.remove(key)
    def contains(self, key: int) -> bool: return key in self._b(key)
if __name__=="__main__":
    o=MyHashSet(); o.add(1); o.add(2)
    assert o.contains(1) is True
    assert o.contains(3) is False
    o.add(2); assert o.contains(2) is True
    o.remove(2); assert o.contains(2) is False
    print("OK")
