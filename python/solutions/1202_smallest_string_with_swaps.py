"""
Swapping characters at any of the given index pairs, any number of
times, return the lexicographically smallest reachable string.
Approach: pairs connect indices into components (union-find); within a
component characters can be permuted freely, so sort each component's
characters into its positions in order.
Time: O(n log n). Space: O(n).
"""
from collections import defaultdict
from typing import List


class Solution:
    def smallestStringWithSwaps(self, s: str,
                                pairs: List[List[int]]) -> str:
        parent = list(range(len(s)))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, b in pairs:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb
        groups = defaultdict(list)
        for i in range(len(s)):
            groups[find(i)].append(i)
        ans = list(s)
        for indices in groups.values():
            chars = sorted(s[i] for i in indices)
            for i, ch in zip(sorted(indices), chars):
                ans[i] = ch
        return "".join(ans)


if __name__ == "__main__":
    sol = Solution()
    assert sol.smallestStringWithSwaps("dcab", [[0, 3], [1, 2]]) == "bacd"
    assert sol.smallestStringWithSwaps(
        "dcab", [[0, 3], [1, 2], [0, 2]]) == "abcd"
    assert sol.smallestStringWithSwaps("cba", [[0, 1], [1, 2]]) == "abc"
    print("OK")
