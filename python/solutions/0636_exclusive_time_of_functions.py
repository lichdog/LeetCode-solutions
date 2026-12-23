"""
Summary: Given start/end logs of nested function calls on a single thread,
compute each function exclusive running time.
Approach: Stack of active functions; between consecutive timestamps, credit
the elapsed span to the function on top of the stack.
Time: O(len(logs)). Space: O(n).
"""
from typing import List


class Solution:
    def exclusiveTime(self, n: int, logs: List[str]) -> List[int]:
        ans = [0] * n
        stack = []
        prev = 0
        for log in logs:
            fid, kind, time = log.split(":")
            fid, time = int(fid), int(time)
            if kind == "start":
                if stack:
                    ans[stack[-1]] += time - prev
                stack.append(fid)
                prev = time
            else:
                ans[stack.pop()] += time - prev + 1
                prev = time + 1
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.exclusiveTime(2, ["0:start:0", "1:start:2", "1:end:5",
                               "0:end:6"]) == [3, 4]
    assert s.exclusiveTime(1, ["0:start:0", "0:start:2", "0:end:5",
                               "0:start:6", "0:end:6", "0:end:7"]) == [8]
    assert s.exclusiveTime(2, ["0:start:0", "0:start:2", "0:end:5",
                               "1:start:6", "1:end:6", "0:end:7"]) == [7, 1]
    print("OK")
