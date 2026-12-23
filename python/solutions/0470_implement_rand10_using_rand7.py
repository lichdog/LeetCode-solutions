"""
Uniform random integer in [1, 10] built only from a uniform rand7() in [1, 7].
Approach: two rand7 calls give a uniform value in [0, 48]; reject the top
nine outcomes so the rest splits evenly into tens.
Time: O(1) expected. Space: O(1).
"""
import random


def rand7() -> int:
    """Stand-in for the judge-provided generator, used by the self-test."""
    return random.randint(1, 7)


class Solution:
    def rand10(self) -> int:
        while True:
            value = (rand7() - 1) * 7 + (rand7() - 1)
            if value < 40:
                return value % 10 + 1


if __name__ == "__main__":
    sol = Solution()
    assert all(1 <= sol.rand10() <= 10 for _ in range(200))
    print("OK")
