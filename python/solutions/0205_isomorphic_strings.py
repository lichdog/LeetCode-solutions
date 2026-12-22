"""
Can characters of s be replaced one-to-one (consistently, and no two
source characters sharing a target) to obtain t?
Approach: track the mapping in both directions in one pass.
Time: O(n). Space: O(alphabet).
"""


class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        forward, backward = {}, {}
        for a, b in zip(s, t):
            if forward.setdefault(a, b) != b:
                return False
            if backward.setdefault(b, a) != a:
                return False
        return True


if __name__ == "__main__":
    sol = Solution()
    assert sol.isIsomorphic("egg", "add") is True
    assert sol.isIsomorphic("foo", "bar") is False
    assert sol.isIsomorphic("paper", "title") is True
    print("OK")
