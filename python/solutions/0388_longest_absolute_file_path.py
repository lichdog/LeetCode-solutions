"""
Length of the longest absolute path to a file in a tab-indented listing.
Approach: keep the path length at each depth on a stack; a line's tab count
is its depth, and lines containing a dot are files.
Time: O(n). Space: O(depth).
"""


class Solution:
    def lengthLongestPath(self, input: str) -> int:
        best = 0
        depth_len = {0: 0}  # depth -> length of path prefix incl. trailing slash
        for line in input.split("\n"):
            depth = line.count("\t")
            name = line[depth:]
            if "." in name:
                best = max(best, depth_len[depth] + len(name))
            else:
                depth_len[depth + 1] = depth_len[depth] + len(name) + 1
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.lengthLongestPath(
        "dir\n\tsubdir1\n\tsubdir2\n\t\tfile.ext") == 20
    assert sol.lengthLongestPath(
        "dir\n\tsubdir1\n\t\tfile1.ext\n\t\tsubsubdir1\n"
        "\tsubdir2\n\t\tsubsubdir2\n\t\t\tfile2.ext") == 32
    assert sol.lengthLongestPath("a") == 0
    print("OK")
