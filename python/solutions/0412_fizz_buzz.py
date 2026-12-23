"""
The FizzBuzz sequence from 1 to n.
Approach: test divisibility by 15, then 3, then 5 for each number.
Time: O(n). Space: O(n) for the output.
"""
from typing import List


class Solution:
    def fizzBuzz(self, n: int) -> List[str]:
        out = []
        for i in range(1, n + 1):
            if i % 15 == 0:
                out.append("FizzBuzz")
            elif i % 3 == 0:
                out.append("Fizz")
            elif i % 5 == 0:
                out.append("Buzz")
            else:
                out.append(str(i))
        return out


if __name__ == "__main__":
    sol = Solution()
    assert sol.fizzBuzz(3) == ["1", "2", "Fizz"]
    assert sol.fizzBuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]
    assert sol.fizzBuzz(15)[-1] == "FizzBuzz"
    print("OK")
