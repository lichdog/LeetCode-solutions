"""
Minimum steps to delete a string of only 'a'/'b', each step removing a
palindromic subsequence.
Approach: 0 if empty, 1 if already a palindrome, else 2 (all a's, then b's).
Time: O(n). Space: O(1).
"""


class Solution:
    def removePalindromeSub(self, s: str) -> int:
        if not s:
            return 0
        return 1 if s == s[::-1] else 2


if __name__ == "__main__":
    s = Solution()
    assert s.removePalindromeSub("ababa") == 1
    assert s.removePalindromeSub("abb") == 2
    assert s.removePalindromeSub("baabb") == 2
    print("OK")
