"""
Distinct substrings of s that also appear in the endless alphabet wrap
"...xyzabc...", counting each distinct substring once.
Approach: for each ending letter keep the longest valid run ending there;
every shorter run ending in that letter is a distinct valid substring too.
Time: O(n). Space: O(alphabet).
"""


class Solution:
    def findSubstringInWraproundString(self, s: str) -> int:
        longest = [0] * 26
        run = 0
        for i, ch in enumerate(s):
            if i and (ord(ch) - ord(s[i - 1])) % 26 == 1:
                run += 1
            else:
                run = 1
            idx = ord(ch) - ord("a")
            longest[idx] = max(longest[idx], run)
        return sum(longest)


if __name__ == "__main__":
    sol = Solution()
    assert sol.findSubstringInWraproundString("a") == 1
    assert sol.findSubstringInWraproundString("cac") == 2
    assert sol.findSubstringInWraproundString("zaba") == 6
    print("OK")
