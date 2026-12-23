"""
k-th smallest entry of the m by n multiplication table.
Approach: binary search value; count entries <= mid row by row.
Time: O(m log(mn)). Space: O(1).
"""
class Solution:
    def findKthNumber(self, m: int, n: int, k: int) -> int:
        lo,hi=1,m*n
        while lo<hi:
            mid=(lo+hi)//2
            cnt=sum(min(n,mid//i) for i in range(1,m+1))
            if cnt<k: lo=mid+1
            else: hi=mid
        return lo

if __name__=="__main__":
    s=Solution()
    assert s.findKthNumber(3,3,5)==3
    assert s.findKthNumber(2,3,6)==6
    print("OK")
