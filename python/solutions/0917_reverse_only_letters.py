"""
Reverse only the letters of a string, leaving other characters in place.
Approach: two pointers swapping letters from both ends.
Time: O(n). Space: O(n).
"""


class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        chars = list(s); i, j = 0, len(chars)-1
        while i < j:
            if not chars[i].isalpha():
                i += 1
            elif not chars[j].isalpha():
                j -= 1
            else:
                chars[i], chars[j] = chars[j], chars[i]
                i += 1; j -= 1
        return "".join(chars)


if __name__ == "__main__":
    s = Solution()
    assert s.reverseOnlyLetters("ab-cd") == "dc-ba"
    assert s.reverseOnlyLetters("a-bC-dEf-ghIj") == "j-Ih-gfE-dCba"
    assert s.reverseOnlyLetters("Test1ng-Leet=code-Q!") == \
        "Qedo1ct-eeLg=ntse-T!"
    print("OK")
