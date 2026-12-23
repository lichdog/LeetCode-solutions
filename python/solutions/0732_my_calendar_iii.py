"""
After each booking, maximum simultaneous overlaps.
Approach: sweep-line delta map over endpoints, rescan sorted points.
Time: O(n log n) per book. Space: O(n).
"""
from collections import defaultdict
class MyCalendarThree:
    def __init__(self): self.delta=defaultdict(int)
    def book(self, startTime: int, endTime: int) -> int:
        self.delta[startTime]+=1; self.delta[endTime]-=1
        cur=best=0
        for t in sorted(self.delta):
            cur+=self.delta[t]; best=max(best,cur)
        return best
if __name__=="__main__":
    c=MyCalendarThree()
    assert [c.book(a,b) for a,b in [(10,20),(50,60),(10,40),(5,15),(5,10),(25,55)]]==[1,1,2,3,3,3]
    print("OK")
