"""
Whether each query can reduce to the pattern by deleting only lowercase letters.
Approach: two pointers; unmatched uppercase letters fail the query.
Time: O(total length). Space: O(number of queries).
"""
from typing import List


class Solution:
    def camelMatch(self, queries: List[str], pattern: str) -> List[bool]:
        def matches(q):
            i = 0
            for ch in q:
                if i < len(pattern) and ch == pattern[i]:
                    i += 1
                elif ch.isupper():
                    return False
            return i == len(pattern)

        return [matches(q) for q in queries]


if __name__ == "__main__":
    sol = Solution()
    assert sol.camelMatch(["FooBar", "FooBarTest", "FootBall", "FrameBuffer", "ForceFeedBack"], "FB") == [True, False, True, True, False]
    assert sol.camelMatch(["FooBar", "FooBarTest", "FootBall", "FrameBuffer", "ForceFeedBack"], "FoBa") == [True, False, True, False, False]
    assert sol.camelMatch(["FooBar", "FooBarTest", "FootBall", "FrameBuffer", "ForceFeedBack"], "FoBaT") == [False, True, False, False, False]
    print("OK")
