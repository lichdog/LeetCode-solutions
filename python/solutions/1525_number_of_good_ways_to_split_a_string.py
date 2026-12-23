"""
Splits where both sides have the same number of distinct letters.
Approach: prefix/suffix distinct counts via sets swept from each side.
Time: O(n * alphabet). Space: O(n).
"""


class Solution:
    def numSplits(self, s: str) -> int:
        right_distinct = [0] * (len(s) + 1)
        seen = set()
        for i in range(len(s) - 1, -1, -1):
            seen.add(s[i])
            right_distinct[i] = len(seen)
        seen.clear()
        good = 0
        for i in range(len(s) - 1):
            seen.add(s[i])
            good += len(seen) == right_distinct[i + 1]
        return good


if __name__ == "__main__":
    s = Solution()
    assert s.numSplits("aacaba") == 2
    assert s.numSplits("abcd") == 1
    assert s.numSplits("aaaaa") == 4
    assert s.numSplits("acbadbaada") == 2
    print("OK")
