"""
For each query [left, right, k], can the substring be rearranged into a
palindrome after replacing at most k characters?
Approach: prefix letter counts give each substring's odd-count letters;
a palindrome needs at most one odd count, and each replacement fixes
two, so the query passes when odd // 2 <= k.
Time: O(26 * (n + q)). Space: O(26 * n).
"""
from typing import List


class Solution:
    def canMakePaliQueries(self, s: str,
                           queries: List[List[int]]) -> List[bool]:
        prefix = [[0] * 26]
        for ch in s:
            row = prefix[-1][:]
            row[ord(ch) - 97] += 1
            prefix.append(row)
        ans = []
        for left, right, k in queries:
            odd = sum((prefix[right + 1][c] - prefix[left][c]) % 2
                      for c in range(26))
            ans.append(odd // 2 <= k)
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.canMakePaliQueries(
        "abcda",
        [[3, 3, 0], [1, 2, 0], [0, 3, 1], [0, 3, 2], [0, 4, 1]]
    ) == [True, False, False, True, True]
    assert sol.canMakePaliQueries("abcd", [[0, 3, 2]]) == [True]
    print("OK")
