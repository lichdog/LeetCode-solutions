"""
S1 = "0"; Sn = S(n-1) + "1" + reverse(invert(S(n-1))). Find its k-th bit.
Approach: recurse on which half k falls into, tracking inversions.
Time: O(n). Space: O(n).
"""


class Solution:
    def findKthBit(self, n: int, k: int) -> str:
        def solve(n, k, flipped):
            if n == 1:
                bit = 0
            else:
                length = 2 ** n - 1
                mid = length // 2 + 1
                if k == mid:
                    bit = 1
                elif k < mid:
                    return solve(n - 1, k, flipped)
                else:
                    return solve(n - 1, length - k + 1, not flipped)
            return str(bit ^ flipped)
        return solve(n, k, False)


if __name__ == "__main__":
    s = Solution()
    assert s.findKthBit(3, 1) == "0"
    assert s.findKthBit(4, 11) == "1"
    assert s.findKthBit(1, 1) == "0"
    assert s.findKthBit(2, 3) == "1"
    print("OK")
