"""
Book half-open intervals if they overlap no existing booking.
Approach: keep sorted starts; check neighbours via bisect.
Time: O(n) per book due to insert. Space: O(n).
"""
import bisect
class MyCalendar:
    def __init__(self): self.events=[]
    def book(self, startTime: int, endTime: int) -> bool:
        i=bisect.bisect_left(self.events,(startTime,endTime))
        if i<len(self.events) and self.events[i][0]<endTime: return False
        if i>0 and self.events[i-1][1]>startTime: return False
        self.events.insert(i,(startTime,endTime)); return True
if __name__=="__main__":
    c=MyCalendar()
    assert c.book(10,20) is True
    assert c.book(15,25) is False
    assert c.book(20,30) is True
    print("OK")
