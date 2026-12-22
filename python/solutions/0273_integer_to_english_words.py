"""
Spell out a non-negative integer in English words.
Approach: split into groups of three digits; render each group with ones/teens/tens words and append its scale (Thousand, Million, Billion).
Time: O(number of digits). Space: O(number of digits).
"""


class Solution:
    def numberToWords(self, num: int) -> str:
        if num == 0:
            return "Zero"
        ones = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven",
                "Eight", "Nine", "Ten", "Eleven", "Twelve", "Thirteen",
                "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen",
                "Nineteen"]
        tens = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty",
                "Seventy", "Eighty", "Ninety"]
        scales = ["", "Thousand", "Million", "Billion"]

        def under_thousand(n):
            words = []
            if n >= 100:
                words += [ones[n // 100], "Hundred"]
                n %= 100
            if n >= 20:
                words.append(tens[n // 10])
                n %= 10
            if n:
                words.append(ones[n])
            return words

        parts = []
        scale = 0
        while num:
            group = num % 1000
            if group:
                words = under_thousand(group)
                if scales[scale]:
                    words.append(scales[scale])
                parts.append(" ".join(words))
            num //= 1000
            scale += 1
        return " ".join(reversed(parts))


if __name__ == "__main__":
    sol = Solution()
    assert sol.numberToWords(123) == "One Hundred Twenty Three"
    assert sol.numberToWords(12345) == "Twelve Thousand Three Hundred Forty Five"
    assert sol.numberToWords(1234567) == (
        "One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven")
    assert sol.numberToWords(0) == "Zero"
    print("OK")
