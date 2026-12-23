"""
k-th smallest fraction p/q from sorted array containing 1 and primes.
Approach: binary search value; count fractions below it with two pointers.
Time: O(n log precision). Space: O(1).
"""
from typing import List
class Solution:
    def kthSmallestPrimeFraction(self, arr: List[int], k: int) -> List[int]:
        lo,hi=0.0,1.0
        while True:
            mid=(lo+hi)/2; cnt=0; best=(0,1); j=1
            for i in range(len(arr)):
                while j<len(arr) and arr[i]>mid*arr[j]: j+=1
                if j>=len(arr): break
                cnt+=len(arr)-j
                if best[0]*arr[j]<arr[i]*best[1]: best=(arr[i],arr[j])
            if cnt==k: return list(best)
            if cnt<k: lo=mid
            else: hi=mid
if __name__=="__main__":
    s=Solution()
    assert s.kthSmallestPrimeFraction([1,2,3,5],3)==[2,5]
    assert s.kthSmallestPrimeFraction([1,7],1)==[1,7]
    print("OK")
