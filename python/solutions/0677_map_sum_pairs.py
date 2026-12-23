"""
Insert key/value (overwriting) and sum values whose key has a prefix.
Approach: store dict; sum over matching keys.
Time: O(n * prefix) per sum. Space: O(n).
"""
class MapSum:
    def __init__(self): self.d={}
    def insert(self, key: str, val: int) -> None: self.d[key]=val
    def sum(self, prefix: str) -> int:
        return sum(v for k,v in self.d.items() if k.startswith(prefix))

if __name__=="__main__":
    m=MapSum(); m.insert("apple",3)
    assert m.sum("ap")==3
    m.insert("app",2)
    assert m.sum("ap")==5
    print("OK")
