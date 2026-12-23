"""
Swap any two characters once; return the length of the longest substring
made of a single repeated character achievable.
Approach: for each letter, slide a window containing at most one other
character; the window is fully usable if another copy of the letter
exists outside it to swap in, otherwise it loses one.
Time: O(26 * n). Space: O(1) besides counts.
"""
from collections import Counter


class Solution:
    def maxRepOpt1(self, text: str) -> int:
        counts = Counter(text)
        best = 1
        for ch, total in counts.items():
            left = 0
            bad = 0
            for right, cur in enumerate(text):
                if cur != ch:
                    bad += 1
                while bad > 1:
                    if text[left] != ch:
                        bad -= 1
                    left += 1
                length = right - left + 1
                usable = length if bad == 0 or total > length - bad \
                    else length - 1
                best = max(best, min(usable, total))
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxRepOpt1("ababa") == 3
    assert sol.maxRepOpt1("aaabaaa") == 6
    assert sol.maxRepOpt1("aaabbaaa") == 4
    assert sol.maxRepOpt1("aaaaa") == 5
    assert sol.maxRepOpt1("abcdef") == 1
    print("OK")
