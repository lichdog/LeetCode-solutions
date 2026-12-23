"""
Count substrings of an a/b/c string containing all three letters.
Approach: sliding window; once valid, every earlier start also works, so
add left+1 for each right end.
Time: O(n). Space: O(1).
"""


class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        count = {c: 0 for c in "abc"}
        left = total = 0
        for ch in s:
            count[ch] += 1
            while all(count.values()):
                count[s[left]] -= 1
                left += 1
            total += left
        return total


if __name__ == "__main__":
    s = Solution()
    assert s.numberOfSubstrings("abcabc") == 10
    assert s.numberOfSubstrings("aaacb") == 3
    assert s.numberOfSubstrings("abc") == 1
    print("OK")
