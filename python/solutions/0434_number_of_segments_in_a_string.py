"""
Number of whitespace-separated segments in a string.
Approach: split on runs of whitespace and count the pieces.
Time: O(n). Space: O(n).
"""


class Solution:
    def countSegments(self, s: str) -> int:
        return len(s.split())


if __name__ == "__main__":
    sol = Solution()
    assert sol.countSegments("Hello, my name is John") == 5
    assert sol.countSegments("Hello") == 1
    assert sol.countSegments("") == 0
    print("OK")
