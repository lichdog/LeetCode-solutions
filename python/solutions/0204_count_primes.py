"""
How many prime numbers are strictly below n.
Approach: sieve of Eratosthenes over a bytearray, crossing out
multiples of each prime starting from its square.
Time: O(n log log n). Space: O(n).
"""


class Solution:
    def countPrimes(self, n: int) -> int:
        if n < 3:
            return 0
        is_prime = bytearray(b"\x01") * n
        is_prime[0] = is_prime[1] = 0
        for p in range(2, int(n ** 0.5) + 1):
            if is_prime[p]:
                start = p * p
                is_prime[start:n:p] = b"\x00" * ((n - 1 - start) // p + 1)
        return sum(is_prime)


if __name__ == "__main__":
    sol = Solution()
    assert sol.countPrimes(10) == 4
    assert sol.countPrimes(0) == 0
    assert sol.countPrimes(1) == 0
    print("OK")
