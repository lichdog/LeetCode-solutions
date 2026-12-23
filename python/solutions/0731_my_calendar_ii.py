"""
Book intervals allowing double but not triple overlap.
Approach: track bookings and their double-overlap regions.
Time: O(n) per book. Space: O(n).
"""
class MyCalendarTwo:
    def __init__(self): self.bookings=[]; self.doubles=[]
    def book(self, startTime: int, endTime: int) -> bool:
        for a,b in self.doubles:
            if startTime<b and a<endTime: return False
        for a,b in self.bookings:
            lo,hi=max(startTime,a),min(endTime,b)
            if lo<hi: self.doubles.append((lo,hi))
        self.bookings.append((startTime,endTime)); return True
if __name__=="__main__":
    c=MyCalendarTwo()
    assert [c.book(a,b) for a,b in [(10,20),(50,60),(10,40),(5,15),(5,10),(25,55)]]==[True,True,True,False,True,True]
    print("OK")
