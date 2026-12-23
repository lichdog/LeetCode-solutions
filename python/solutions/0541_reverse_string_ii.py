"""
Summary: In every block of 2k characters, reverse the first k (or fewer at the
end).
Approach: Slice the string into 2k chunks and reverse each chunk prefix.
Time: O(n). Space: O(n).
"""


class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        out = []
        for i in range(0, len(s), 2 * k):
            chunk = s[i:i + 2 * k]
            out.append(chunk[:k][::-1] + chunk[k:])
        return "".join(out)


if __name__ == "__main__":
    s = Solution()
    assert s.reverseStr("abcdefg", 2) == "bacdfeg"
    assert s.reverseStr("abcd", 2) == "bacd"
    print("OK")
