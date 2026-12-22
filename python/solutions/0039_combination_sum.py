"""
39. Combination Sum (Medium) - Backtracking
Summary: Combinations of candidates (unlimited reuse) summing to target.
Approach: Sort candidates, backtrack from an index (allow reuse by not
advancing), prune when candidate exceeds remaining sum.
Complexity: O(2^(target/min)) worst time, O(target/min) space.
"""
from typing import List

class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        out, path = [], []
        def bt(start, remain):
            if remain == 0:
                out.append(path.copy())
                return
            for i in range(start, len(candidates)):
                v = candidates[i]
                if v > remain:
                    break
                path.append(v)
                bt(i, remain - v)
                path.pop()
        bt(0, target)
        return out

if __name__ == "__main__":
    s = Solution()
    assert sorted(s.combinationSum([2,3,6,7], 7)) == [[2,2,3],[7]]
    assert sorted(s.combinationSum([2,3,5], 8)) == [[2,2,2,2],[2,3,3],[3,5]]
    assert s.combinationSum([2], 1) == []
    print("OK")
