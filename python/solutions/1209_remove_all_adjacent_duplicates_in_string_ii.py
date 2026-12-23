"""
Repeatedly delete groups of k equal adjacent characters until none
remain, and return the final string.
Approach: stack of (character, run length); a run reaching k is popped,
which may merge the runs either side of it.
Time: O(n). Space: O(n).
"""


class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        stack = []
        for ch in s:
            if stack and stack[-1][0] == ch:
                stack[-1][1] += 1
                if stack[-1][1] == k:
                    stack.pop()
            else:
                stack.append([ch, 1])
        return "".join(ch * count for ch, count in stack)


if __name__ == "__main__":
    sol = Solution()
    assert sol.removeDuplicates("abcd", 2) == "abcd"
    assert sol.removeDuplicates("deeedbbcccbdaa", 3) == "aa"
    assert sol.removeDuplicates("pbbcggttciiippooaais", 2) == "ps"
    print("OK")
