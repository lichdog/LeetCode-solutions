"""
Expand an encoded string like "3[a2[c]]" into its full text.
Approach: one scan with a stack of (text so far, repeat count) frames pushed
at each opening bracket.
Time: O(output length). Space: O(output length).
"""


class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        current = []
        number = 0
        for ch in s:
            if ch.isdigit():
                number = number * 10 + int(ch)
            elif ch == "[":
                stack.append(("".join(current), number))
                current, number = [], 0
            elif ch == "]":
                prefix, repeat = stack.pop()
                current = [prefix + "".join(current) * repeat]
            else:
                current.append(ch)
        return "".join(current)


if __name__ == "__main__":
    sol = Solution()
    assert sol.decodeString("3[a]2[bc]") == "aaabcbc"
    assert sol.decodeString("3[a2[c]]") == "accaccacc"
    assert sol.decodeString("2[abc]3[cd]ef") == "abcabccdcdcdef"
    print("OK")
