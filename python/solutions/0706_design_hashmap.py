"""
Hash map without built-in hash table libraries.
Approach: bucket array of [key, value] pairs.
Time: O(1) average. Space: O(n).
"""
class MyHashMap:
    def __init__(self): self.buckets=[[] for _ in range(1009)]
    def _b(self,key): return self.buckets[key%1009]
    def put(self, key: int, value: int) -> None:
        for pair in self._b(key):
            if pair[0]==key: pair[1]=value; return
        self._b(key).append([key,value])
    def get(self, key: int) -> int:
        for k,v in self._b(key):
            if k==key: return v
        return -1
    def remove(self, key: int) -> None:
        b=self._b(key); self.buckets[key%1009]=[p for p in b if p[0]!=key]
if __name__=="__main__":
    o=MyHashMap(); o.put(1,1); o.put(2,2)
    assert o.get(1)==1
    assert o.get(3)==-1
    o.put(2,1); assert o.get(2)==1
    o.remove(2); assert o.get(2)==-1
    print("OK")
