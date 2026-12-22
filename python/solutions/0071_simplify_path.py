"""
Canonicalize an absolute Unix path: collapse slashes and ".",
resolve ".." by going up one level (never above root).
Approach: stack of directory names from splitting on "/".
Time: O(n). Space: O(n).
"""


class Solution:
    def simplifyPath(self, path: str) -> str:
        parts = []
        for comp in path.split("/"):
            if comp in ("", "."):
                continue
            if comp == "..":
                if parts:
                    parts.pop()
            else:
                parts.append(comp)
        return "/" + "/".join(parts)


if __name__ == "__main__":
    sol = Solution()
    assert sol.simplifyPath("/home/") == "/home"
    assert sol.simplifyPath("/home//foo/") == "/home/foo"
    assert sol.simplifyPath("/home/user/Documents/../Pictures") == \
        "/home/user/Pictures"
    assert sol.simplifyPath("/../") == "/"
    assert sol.simplifyPath("/.../a/../b/c/../d/./") == "/.../b/d"
    print("OK")
