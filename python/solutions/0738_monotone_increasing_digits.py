"""
Largest number <= n whose digits are non-decreasing.
Approach: find first descent, decrement before it and fill 9s.
Time: O(d). Space: O(d).
"""
class Solution:
    def monotoneIncreasingDigits(self, n: int) -> int:
        d=list(str(n)); mark=len(d)
        for i in range(len(d)-1,0,-1):
            if d[i]<d[i-1]:
                mark=i; d[i-1]=str(int(d[i-1])-1)
        for i in range(mark,len(d)): d[i]="9"
        return int("".join(d))
if __name__=="__main__":
    s=Solution()
    assert s.monotoneIncreasingDigits(10)==9
    assert s.monotoneIncreasingDigits(1234)==1234
    assert s.monotoneIncreasingDigits(332)==299
    print("OK")
