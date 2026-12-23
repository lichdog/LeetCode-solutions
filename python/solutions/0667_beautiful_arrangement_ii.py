"""
Permutation of 1..n with exactly k distinct adjacent absolute differences.
Approach: zig-zag between low and high for k steps, then append the rest.
Time: O(n). Space: O(n).
"""
from typing import List

class Solution:
    def constructArray(self, n: int, k: int) -> List[int]:
        ans=[]; l,r=1,k+1
        while l<=r:
            if len(ans)%2==0: ans.append(l); l+=1
            else: ans.append(r); r-=1
        ans.extend(range(k+2,n+1))
        return ans

if __name__=="__main__":
    s=Solution()
    assert s.constructArray(3,1)==[1,2,3]
    assert s.constructArray(3,2)==[1,3,2]
    print("OK")
