"""
Count index triples i<j<k whose values sum to target, modulo 1e9+7.
Approach: count value frequencies and combine distinct value triples
with combinatorial weights.
Time: O(m^2) for m distinct values. Space: O(m).
"""
from typing import List
from collections import Counter


class Solution:
    def threeSumMulti(self, arr: List[int], target: int) -> int:
        MOD = 10**9 + 7
        cnt = Counter(arr)
        vals = sorted(cnt)
        ans = 0
        for ii, a in enumerate(vals):
            for b in vals[ii:]:
                c = target - a - b
                if c < b or c not in cnt:
                    continue
                if a == b == c:
                    n = cnt[a]; ans += n*(n-1)*(n-2)//6
                elif a == b:
                    n = cnt[a]; ans += n*(n-1)//2 * cnt[c]
                elif b == c:
                    n = cnt[b]; ans += cnt[a] * n*(n-1)//2
                else:
                    ans += cnt[a] * cnt[b] * cnt[c]
        return ans % MOD


if __name__ == "__main__":
    s = Solution()
    assert s.threeSumMulti([1,1,2,2,3,3,4,4,5,5], 8) == 20
    assert s.threeSumMulti([1,1,2,2,2,2], 5) == 12
    print("OK")
