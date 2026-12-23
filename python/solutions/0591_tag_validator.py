"""
Summary: Validate a simplified XML-like string: one root tag wrapping
everything, properly nested tags with uppercase names of length 1-9, and
CDATA sections of the form <![CDATA[...]]>.
Approach: Scan with a stack of open tags; handle CDATA by searching for its
terminator, reject stray text outside the root and any malformed tag.
Time: O(n). Space: O(n).
"""


class Solution:
    def isValid(self, code: str) -> bool:
        stack = []
        i, n = 0, len(code)
        seen_root = False
        while i < n:
            if i > 0 and not stack:
                return False
            if code.startswith("<![CDATA[", i):
                if not stack:
                    return False
                end = code.find("]]>", i + 9)
                if end < 0:
                    return False
                i = end + 3
            elif code.startswith("</", i):
                end = code.find(">", i + 2)
                if end < 0:
                    return False
                name = code[i + 2:end]
                if not stack or stack[-1] != name:
                    return False
                stack.pop()
                i = end + 1
            elif code[i] == "<":
                end = code.find(">", i + 1)
                if end < 0:
                    return False
                name = code[i + 1:end]
                if not (1 <= len(name) <= 9 and name.isupper() and name.isalpha()):
                    return False
                stack.append(name)
                seen_root = True
                i = end + 1
            else:
                if not stack:
                    return False
                i += 1
        return seen_root and not stack


if __name__ == "__main__":
    s = Solution()
    assert s.isValid("<DIV>This is the first line <![CDATA[<div>]]></DIV>") is True
    assert s.isValid("<DIV>>>  ![cdata[]] <![CDATA[<div>]>]]>]]>>]</DIV>") is True
    assert s.isValid("<A>  <B> </A>   </B>") is False
    print("OK")
