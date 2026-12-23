"""
Whether a sequence of unit moves ends back at the origin.
Approach: track x and y displacement.
Time: O(n). Space: O(1).
"""
class Solution:
    def judgeCircle(self, moves: str) -> bool:
        x=y=0
        for m in moves:
            if m=="U": y+=1
            elif m=="D": y-=1
            elif m=="L": x-=1
            else: x+=1
        return x==0 and y==0

if __name__=="__main__":
    s=Solution()
    assert s.judgeCircle("UD") is True
    assert s.judgeCircle("LL") is False
    print("OK")
