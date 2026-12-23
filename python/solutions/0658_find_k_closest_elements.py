"""
The k values closest to x in a sorted array, in sorted order.
Approach: binary-search the left edge of the length-k window.
Time: O(log(n-k)+k). Space: O(k) for output.
"""
from typing import List

class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        lo,hi=0,len(arr)-k
        while lo<hi:
            mid=(lo+hi)//2
            if x-arr[mid] > arr[mid+k]-x: lo=mid+1
            else: hi=mid
        return arr[lo:lo+k]

if __name__=="__main__":
    s=Solution()
    assert s.findClosestElements([1,2,3,4,5],4,3)==[1,2,3,4]
    assert s.findClosestElements([1,2,3,4,5],4,-1)==[1,2,3,4]
    print("OK")
