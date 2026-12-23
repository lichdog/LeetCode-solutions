"""
Count permutations of 1..n in which prime numbers sit at prime
(1-based) indices, modulo 1e9+7.
Approach: primes must permute among the prime slots and non-primes among
the rest, so the answer is (primes)! * (n - primes)!; count primes with
a sieve.
Time: O(n log log n). Space: O(n).
"""
from math import factorial


class Solution:
    def numPrimeArrangements(self, n: int) -> int:
        is_prime = [True] * (n + 1)
        if n >= 0:
            is_prime[0] = False
        if n >= 1:
            is_prime[1] = False
        for p in range(2, int(n ** 0.5) + 1):
            if is_prime[p]:
                for multiple in range(p * p, n + 1, p):
                    is_prime[multiple] = False
        primes = sum(is_prime)
        return factorial(primes) * factorial(n - primes) % (10 ** 9 + 7)


if __name__ == "__main__":
    sol = Solution()
    assert sol.numPrimeArrangements(5) == 12
    assert sol.numPrimeArrangements(100) == 682289015
    print("OK")
