"""
Whether equality/inequality equations over single letters can all hold.
Approach: union-find over equalities, then check no inequality joins equal letters.
Time: O(n alpha). Space: O(1).
"""
from typing import List


class Solution:
    def equationsPossible(self, equations: List[str]) -> bool:
        parent = list(range(26))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for eq in equations:
            if eq[1] == '=':
                ra, rb = find(ord(eq[0]) - 97), find(ord(eq[3]) - 97)
                parent[ra] = rb
        return all(find(ord(eq[0]) - 97) != find(ord(eq[3]) - 97)
                   for eq in equations if eq[1] == '!')


if __name__ == "__main__":
    sol = Solution()
    assert sol.equationsPossible(["a==b", "b!=a"]) is False
    assert sol.equationsPossible(["b==a", "a==b"]) is True
    print("OK")
