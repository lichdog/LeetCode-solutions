"""
The person trusted by everyone else who trusts nobody, or -1.
Approach: score +1 per incoming trust, -1 per outgoing; judge scores n-1.
Time: O(n + trust). Space: O(n).
"""
from typing import List


class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        score = [0] * (n + 1)
        for a, b in trust:
            score[a] -= 1
            score[b] += 1
        for person in range(1, n + 1):
            if score[person] == n - 1:
                return person
        return -1


if __name__ == "__main__":
    sol = Solution()
    assert sol.findJudge(2, [[1, 2]]) == 2
    assert sol.findJudge(3, [[1, 3], [2, 3]]) == 3
    assert sol.findJudge(3, [[1, 3], [2, 3], [3, 1]]) == -1
    print("OK")
