"""
Swap characters between two equal-length strings over {x, y} (one
character from each per swap); minimum swaps to make them equal, or -1.
Approach: mismatches come in xy and yx types; two of the same type take
one swap, one of each takes two, and an odd total is impossible.
Time: O(n). Space: O(1).
"""


class Solution:
    def minimumSwap(self, s1: str, s2: str) -> int:
        xy = sum(1 for a, b in zip(s1, s2) if a == "x" and b == "y")
        yx = sum(1 for a, b in zip(s1, s2) if a == "y" and b == "x")
        if (xy + yx) % 2:
            return -1
        return xy // 2 + yx // 2 + (2 if xy % 2 else 0)


if __name__ == "__main__":
    sol = Solution()
    assert sol.minimumSwap("xx", "yy") == 1
    assert sol.minimumSwap("xy", "yx") == 2
    assert sol.minimumSwap("xx", "xy") == -1
    assert sol.minimumSwap("xxyyxyxyxx", "xyyxyxxxyx") == 4
    print("OK")
