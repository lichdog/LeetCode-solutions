"""
Remove every folder that is a sub-folder of another folder in the list.
Approach: sort lexicographically so a parent precedes its sub-folders,
then keep a folder only if it does not start with the last kept folder
followed by a slash.
Time: O(n log n). Space: O(n).
"""
from typing import List


class Solution:
    def removeSubfolders(self, folder: List[str]) -> List[str]:
        ans = []
        for path in sorted(folder):
            if not ans or not path.startswith(ans[-1] + "/"):
                ans.append(path)
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.removeSubfolders(
        ["/a", "/a/b", "/c/d", "/c/d/e", "/c/f"]) == ["/a", "/c/d", "/c/f"]
    assert sol.removeSubfolders(["/a", "/a/b/c", "/a/b/d"]) == ["/a"]
    assert sol.removeSubfolders(
        ["/a/b/c", "/a/b/ca", "/a/b/d"]) == ["/a/b/c", "/a/b/ca", "/a/b/d"]
    print("OK")
