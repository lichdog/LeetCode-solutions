"""
Repeatedly delete a non-empty prefix and a non-empty suffix that consist
of the same character, until that is no longer possible; report the
shortest length achievable.
Approach: two pointers from both ends; while they show the same
character, skip the whole run of that character on each side.
Time: O(n). Space: O(1).
"""


class Solution:
    def minimumLength(self, s: str) -> int:
        left, right = 0, len(s) - 1
        while left < right and s[left] == s[right]:
            ch = s[left]
            while left <= right and s[left] == ch:
                left += 1
            while right >= left and s[right] == ch:
                right -= 1
        return right - left + 1


if __name__ == "__main__":
    sol = Solution()
    assert sol.minimumLength("ca") == 2
    assert sol.minimumLength("cabaabac") == 0
    assert sol.minimumLength("aabccabba") == 3
    print("OK")
