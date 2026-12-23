"""
Parse a nested list written like "[123,[456,[789]]]" (or a bare integer) into
NestedInteger objects.
Approach: scan once with a stack of open lists, accumulating digits (and a
sign) until a delimiter closes the current integer.
Time: O(n). Space: O(depth).
"""


class NestedInteger:
    def __init__(self, value=None):
        self._value = value
        self._list = [] if value is None else None

    def isInteger(self) -> bool:
        return self._list is None

    def add(self, elem: "NestedInteger") -> None:
        self._list.append(elem)

    def setInteger(self, value: int) -> None:
        self._value = value
        self._list = None

    def getInteger(self):
        return self._value

    def getList(self):
        return self._list


class Solution:
    def deserialize(self, s: str) -> NestedInteger:
        if s[0] != "[":
            return NestedInteger(int(s))
        stack = []
        number = None
        sign = 1
        root = None
        for ch in s:
            if ch == "[":
                node = NestedInteger()
                if stack:
                    stack[-1].add(node)
                stack.append(node)
            elif ch == "-":
                sign = -1
            elif ch.isdigit():
                number = (number or 0) * 10 + int(ch)
            elif ch in ",]":
                if number is not None:
                    stack[-1].add(NestedInteger(sign * number))
                    number, sign = None, 1
                if ch == "]":
                    root = stack.pop()
        return root


if __name__ == "__main__":
    sol = Solution()
    assert sol.deserialize("324").getInteger() == 324
    parsed = sol.deserialize("[123,[456,[789]]]")
    items = parsed.getList()
    assert items[0].getInteger() == 123
    assert items[1].getList()[0].getInteger() == 456
    assert items[1].getList()[1].getList()[0].getInteger() == 789
    print("OK")
