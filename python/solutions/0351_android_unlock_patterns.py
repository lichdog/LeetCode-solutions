"""
Count unlock patterns on a 3x3 grid using between m and n distinct dots.
Approach: backtrack over dots, allowing a jump over a middle dot only once that dot is already used; symmetry cuts the starts to a corner, an edge and the center.
Time: O(9!). Space: O(9).
"""


class Solution:
    def numberOfPatterns(self, m: int, n: int) -> int:
        jump = [[0] * 10 for _ in range(10)]
        for a, b, mid in [(1, 3, 2), (4, 6, 5), (7, 9, 8), (1, 7, 4),
                          (2, 8, 5), (3, 9, 6), (1, 9, 5), (3, 7, 5)]:
            jump[a][b] = jump[b][a] = mid
        used = [False] * 10

        def dfs(last, length):
            total = 1 if length >= m else 0
            if length == n:
                return total
            for nxt in range(1, 10):
                mid = jump[last][nxt]
                if not used[nxt] and (mid == 0 or used[mid]):
                    used[nxt] = True
                    total += dfs(nxt, length + 1)
                    used[nxt] = False
            return total

        ans = 0
        for start, ways in ((1, 4), (2, 4), (5, 1)):
            used[start] = True
            ans += ways * dfs(start, 1)
            used[start] = False
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.numberOfPatterns(1, 1) == 9
    assert sol.numberOfPatterns(1, 2) == 65
    print("OK")
