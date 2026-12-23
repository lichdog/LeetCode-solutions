"""
Letters at matching positions of s1 and s2 are equivalent; rewrite baseStr using the smallest letter of each equivalence class.
Approach: union-find over 26 letters, always attaching the larger root under the smaller.
Time: O(n alpha). Space: O(1).
"""


class Solution:
    def smallestEquivalentString(self, s1: str, s2: str, baseStr: str) -> str:
        parent = list(range(26))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for a, b in zip(s1, s2):
            ra, rb = find(ord(a) - 97), find(ord(b) - 97)
            if ra != rb:
                parent[max(ra, rb)] = min(ra, rb)
        return ''.join(chr(find(ord(c) - 97) + 97) for c in baseStr)


if __name__ == "__main__":
    sol = Solution()
    assert sol.smallestEquivalentString("parker", "morris", "parser") == "makkek"
    assert sol.smallestEquivalentString("hello", "world", "hold") == "hdld"
    assert sol.smallestEquivalentString("leetcode", "programs", "sourcecode") == "aauaaaaada"
    print("OK")
