"""
Split a string into the maximum number of distinct substrings.
Approach: backtracking over cut points with a used-set, pruning when even
taking every remaining character singly cannot beat the best.
Time: O(2^n) worst case. Space: O(n).
"""


class Solution:
    def maxUniqueSplit(self, s: str) -> int:
        best = 0
        def dfs(i, used):
            nonlocal best
            if len(used) + (len(s) - i) <= best:
                return
            if i == len(s):
                best = max(best, len(used))
                return
            for j in range(i + 1, len(s) + 1):
                piece = s[i:j]
                if piece not in used:
                    used.add(piece)
                    dfs(j, used)
                    used.remove(piece)
        dfs(0, set())
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.maxUniqueSplit("ababccc") == 5
    assert s.maxUniqueSplit("aba") == 2
    assert s.maxUniqueSplit("aa") == 1
    print("OK")
