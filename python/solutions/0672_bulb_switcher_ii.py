"""
Distinct bulb configurations after exactly presses button operations.
Approach: only first min(n,3) bulbs matter; enumerate 16 operation parities
and keep those using at most presses with matching parity.
Time: O(1). Space: O(1).
"""
class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        seen=set(); m=min(n,3)
        for mask in range(16):
            ops=bin(mask).count("1")
            if ops>presses or (presses-ops)%2: continue
            state=[]
            for i in range(m):
                v=1
                if mask&1: v^=1
                if mask&2 and i%2==0: v^=1
                if mask&4 and i%2==1: v^=1
                if mask&8 and i%3==0: v^=1
                state.append(v)
            seen.add(tuple(state))
        return len(seen)

if __name__=="__main__":
    s=Solution()
    assert s.flipLights(1,1)==2
    assert s.flipLights(2,1)==3
    assert s.flipLights(3,1)==4
    print("OK")
