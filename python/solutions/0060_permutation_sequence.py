"""
Return the kth permutation of the digits 1..n in lexicographic order.
Approach: factorial number system; each digit choice skips whole blocks of (remaining-1)! permutations.
Time: O(n^2). Space: O(n).
"""
from math import factorial


class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        digits = list(range(1, n + 1))
        k -= 1
        out = []
        for remaining in range(n, 0, -1):
            block = factorial(remaining - 1)
            idx, k = divmod(k, block)
            out.append(str(digits.pop(idx)))
        return "".join(out)


if __name__ == "__main__":
    sol = Solution()
    assert sol.getPermutation(3, 3) == "213"
    assert sol.getPermutation(4, 9) == "2314"
    assert sol.getPermutation(3, 1) == "123"
    print("OK")
