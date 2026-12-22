"""
Longest substring containing at most k distinct characters.
Approach: sliding window with per-character counts; shrink from the left whenever the distinct count exceeds k.
Time: O(n). Space: O(k).
"""
from collections import Counter


class Solution:
    def lengthOfLongestSubstringKDistinct(self, s: str, k: int) -> int:
        counts = Counter()
        left = 0
        ans = 0
        for right, ch in enumerate(s):
            counts[ch] += 1
            while len(counts) > k:
                counts[s[left]] -= 1
                if counts[s[left]] == 0:
                    del counts[s[left]]
                left += 1
            ans = max(ans, right - left + 1)
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.lengthOfLongestSubstringKDistinct("eceba", 2) == 3
    assert sol.lengthOfLongestSubstringKDistinct("aa", 1) == 2
    print("OK")
