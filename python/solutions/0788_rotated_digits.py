"""
Count 1..n that rotate to a different valid number (2,5,6,9 flip).
Approach: digits must avoid 3,4,7 and include a flipping digit.
Time: O(n log n). Space: O(1).
"""
class Solution:
    def rotatedDigits(self, n: int) -> int:
        ans=0
        for x in range(1,n+1):
            d=str(x)
            if any(c in "347" for c in d): continue
            if any(c in "2569" for c in d): ans+=1
        return ans
if __name__=="__main__":
    s=Solution()
    assert s.rotatedDigits(10)==4
    assert s.rotatedDigits(2)==1
    assert s.rotatedDigits(1)==0
    print("OK")
