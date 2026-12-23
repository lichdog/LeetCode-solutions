"""
Dominoes pushed left/right topple neighbours each second; find the final
state.
Approach: examine each run of standing dominoes between two pushed ones
(or the ends) and fill it according to the forces at its borders.
Time: O(n). Space: O(n).
"""


class Solution:
    def pushDominoes(self, dominoes: str) -> str:
        s = "L" + dominoes + "R"
        out = []
        i = 0
        while i < len(s) - 1:
            j = i + 1
            while j < len(s) and s[j] == ".":
                j += 1
            left, right = s[i], s[j]
            gap = j - i - 1
            out.append(left)
            if left == right:
                out.append(left * gap)
            elif left == "R" and right == "L":
                out.append("R"*(gap//2) + "."*(gap % 2) + "L"*(gap//2))
            else:
                out.append("." * gap)
            i = j
        return "".join(out)[1:]


if __name__ == "__main__":
    s = Solution()
    assert s.pushDominoes("RR.L") == "RR.L"
    assert s.pushDominoes(".L.R...LR..L..") == "LL.RR.LLRRLL.."
    print("OK")
