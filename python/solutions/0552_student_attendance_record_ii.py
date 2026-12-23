"""
Summary: Count length-n records over P/A/L that are rewardable: fewer than two
absences and no three consecutive lates, modulo 1e9+7.
Approach: DP over days with state (absences used, trailing late streak).
Time: O(n). Space: O(1).
"""


class Solution:
    def checkRecord(self, n: int) -> int:
        mod = 10 ** 9 + 7
        # dp[a][l]: a absences so far, l consecutive lates ending here
        dp = [[0, 0, 0], [0, 0, 0]]
        dp[0][0] = 1
        for _ in range(n):
            nxt = [[0, 0, 0], [0, 0, 0]]
            for a in range(2):
                for l in range(3):
                    cur = dp[a][l]
                    if not cur:
                        continue
                    nxt[a][0] = (nxt[a][0] + cur) % mod          # P
                    if a == 0:
                        nxt[1][0] = (nxt[1][0] + cur) % mod      # A
                    if l < 2:
                        nxt[a][l + 1] = (nxt[a][l + 1] + cur) % mod  # L
            dp = nxt
        return sum(sum(row) for row in dp) % mod


if __name__ == "__main__":
    s = Solution()
    assert s.checkRecord(2) == 8
    assert s.checkRecord(1) == 3
    assert s.checkRecord(10101) == 183236316
    print("OK")
