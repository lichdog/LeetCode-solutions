"""
Count of digit 1 appearing in every integer from 0 up to n.
Approach: count contributions place by place; for each decimal
position, look at the higher part, current digit and lower part.
Time: O(log n). Space: O(1).
"""


class Solution:
    def countDigitOne(self, n: int) -> int:
        count = 0
        factor = 1
        while factor <= n:
            higher = n // (factor * 10)
            current = (n // factor) % 10
            lower = n % factor
            if current == 0:
                count += higher * factor
            elif current == 1:
                count += higher * factor + lower + 1
            else:
                count += (higher + 1) * factor
            factor *= 10
        return count


if __name__ == "__main__":
    sol = Solution()
    assert sol.countDigitOne(13) == 6
    assert sol.countDigitOne(0) == 0
    print("OK")
