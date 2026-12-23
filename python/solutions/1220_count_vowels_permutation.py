"""
Count strings of length n over the vowels where a is followed only by
e, e by a or i, i by a/e/o/u, o by i or u, and u only by a; modulo
1e9+7.
Approach: DP over the last vowel, applying the allowed transitions each
step with five counters.
Time: O(n). Space: O(1).
"""


class Solution:
    def countVowelPermutation(self, n: int) -> int:
        mod = 10 ** 9 + 7
        a = e = i = o = u = 1
        for _ in range(n - 1):
            a, e, i, o, u = (
                (e + i + u) % mod,
                (a + i) % mod,
                (e + o) % mod,
                i,
                (i + o) % mod,
            )
        return (a + e + i + o + u) % mod


if __name__ == "__main__":
    sol = Solution()
    assert sol.countVowelPermutation(1) == 5
    assert sol.countVowelPermutation(2) == 10
    assert sol.countVowelPermutation(5) == 68
    print("OK")
