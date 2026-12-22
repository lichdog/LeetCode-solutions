"""
46. Permutations (Medium) - Backtracking
Summary: All orderings of distinct integers.
Approach: Backtrack, tracking used flags; append when path is full.
Complexity: O(n! * n) time, O(n) recursion space.
"""
from typing import List

class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        out, path = [], []
        used = [False] * len(nums)
        def bt():
            if len(path) == len(nums):
                out.append(path.copy())
                return
            for i, v in enumerate(nums):
                if not used[i]:
                    used[i] = True
                    path.append(v)
                    bt()
                    path.pop()
                    used[i] = False
        bt()
        return out

if __name__ == "__main__":
    s = Solution()
    assert sorted(s.permute([1,2,3])) == sorted(
        [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]])
    assert s.permute([0,1]) == [[0,1],[1,0]]
    assert s.permute([1]) == [[1]]
    print("OK")
