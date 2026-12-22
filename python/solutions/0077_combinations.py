"""
77. Combinations (Medium) - Backtracking
Summary: All k-element subsets of {1..n}.
Approach: Backtrack choosing next value from start..n, pruning when
remaining numbers cannot fill the combination.
Complexity: O(C(n,k) * k) time, O(k) recursion space.
"""
from typing import List

class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        out, path = [], []
        def bt(start):
            if len(path) == k:
                out.append(path.copy())
                return
            # need (k - len(path)) more from start..n
            for v in range(start, n - (k - len(path)) + 2):
                path.append(v)
                bt(v + 1)
                path.pop()
        bt(1)
        return out

if __name__ == "__main__":
    s = Solution()
    assert s.combine(4, 2) == [[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]]
    assert s.combine(1, 1) == [[1]]
    print("OK")
