"""
Singly linked list with indexed get/add/delete.
Approach: dummy head node plus size counter.
Time: O(n) per indexed op. Space: O(n).
"""
class _Node:
    def __init__(self,val=0,nxt=None): self.val,self.next=val,nxt
class MyLinkedList:
    def __init__(self): self.head=_Node(); self.size=0
    def _at(self,index):
        n=self.head
        for _ in range(index+1): n=n.next
        return n
    def get(self, index: int) -> int:
        return self._at(index).val if 0<=index<self.size else -1
    def addAtHead(self, val: int) -> None: self.addAtIndex(0,val)
    def addAtTail(self, val: int) -> None: self.addAtIndex(self.size,val)
    def addAtIndex(self, index: int, val: int) -> None:
        if index<0: index=0
        if index>self.size: return
        prev=self.head
        for _ in range(index): prev=prev.next
        prev.next=_Node(val,prev.next); self.size+=1
    def deleteAtIndex(self, index: int) -> None:
        if not 0<=index<self.size: return
        prev=self.head
        for _ in range(index): prev=prev.next
        prev.next=prev.next.next; self.size-=1
if __name__=="__main__":
    o=MyLinkedList(); o.addAtHead(1); o.addAtTail(3); o.addAtIndex(1,2)
    assert o.get(1)==2
    o.deleteAtIndex(1)
    assert o.get(1)==3
    print("OK")
