"""
Count numbers in range whose popcount is prime.
Approach: test popcount against small prime set.
Time: O(range). Space: O(1).
"""
class Solution:
    def countPrimeSetBits(self, left: int, right: int) -> int:
        primes={2,3,5,7,11,13,17,19}
        return sum(bin(n).count("1") in primes for n in range(left,right+1))
if __name__=="__main__":
    s=Solution()
    assert s.countPrimeSetBits(6,10)==4
    assert s.countPrimeSetBits(10,15)==5
    print("OK")
