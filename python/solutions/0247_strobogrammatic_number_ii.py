"""
All strobogrammatic numbers of a given length, with no leading zero
unless the length is one.
Approach: build outward from the centre, wrapping shorter strings
in each valid mirror pair; the outermost layer skips 0.
Time: O(5^(n/2) * n). Space: O(5^(n/2) * n) for the result.
"""
from typing import List


class Solution:
    def findStrobogrammatic(self, n: int) -> List[str]:
        pairs = [("0", "0"), ("1", "1"), ("6", "9"), ("8", "8"), ("9", "6")]

        def build(length: int, outermost: bool) -> List[str]:
            if length == 0:
                return [""]
            if length == 1:
                return ["0", "1", "8"]
            result = []
            for inner in build(length - 2, False):
                for left, right in pairs:
                    if outermost and left == "0":
                        continue
                    result.append(left + inner + right)
            return result

        return build(n, True)


if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.findStrobogrammatic(2)) == ["11", "69", "88", "96"]
    assert sorted(sol.findStrobogrammatic(1)) == ["0", "1", "8"]
    print("OK")
