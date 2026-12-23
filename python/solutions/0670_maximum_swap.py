"""
Largest number obtainable by swapping at most two digits.
Approach: record last index of each digit; swap first improvable digit.
Time: O(d). Space: O(1).
"""
class Solution:
    def maximumSwap(self, num: int) -> int:
        d=list(str(num)); last={c:i for i,c in enumerate(d)}
        for i,c in enumerate(d):
            for bigger in "9876543210":
                if bigger<=c: break
                if last.get(bigger,-1)>i:
                    j=last[bigger]; d[i],d[j]=d[j],d[i]
                    return int("".join(d))
        return num

if __name__=="__main__":
    s=Solution()
    assert s.maximumSwap(2736)==7236
    assert s.maximumSwap(9973)==9973
    print("OK")
