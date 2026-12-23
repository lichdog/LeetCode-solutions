"""
Whether parentheses with wildcards can be balanced.
Approach: track possible open-count interval [low, high].
Time: O(n). Space: O(1).
"""
class Solution:
    def checkValidString(self, s: str) -> bool:
        lo=hi=0
        for c in s:
            if c=="(": lo+=1; hi+=1
            elif c==")": lo-=1; hi-=1
            else: lo-=1; hi+=1
            if hi<0: return False
            lo=max(lo,0)
        return lo==0

if __name__=="__main__":
    s=Solution()
    assert s.checkValidString("()") is True
    assert s.checkValidString("(*)") is True
    assert s.checkValidString("(*))") is True
    print("OK")
