"""
A transaction "name,time,amount,city" is invalid if its amount exceeds
1000, or the same person has another transaction within 60 minutes in a
different city. Return all invalid transactions.
Approach: parse all, group indices by name, and mark a transaction if it
is over the amount limit or conflicts with a same-name transaction.
Time: O(n^2) worst case within a name group. Space: O(n).
"""
from collections import defaultdict
from typing import List


class Solution:
    def invalidTransactions(self, transactions: List[str]) -> List[str]:
        parsed = []
        by_name = defaultdict(list)
        for i, t in enumerate(transactions):
            name, time, amount, city = t.split(",")
            parsed.append((name, int(time), int(amount), city))
            by_name[name].append(i)
        invalid = [False] * len(transactions)
        for i, (name, time, amount, city) in enumerate(parsed):
            if amount > 1000:
                invalid[i] = True
            for j in by_name[name]:
                if j != i:
                    _, other_time, _, other_city = parsed[j]
                    if other_city != city and abs(other_time - time) <= 60:
                        invalid[i] = True
                        break
        return [t for t, bad in zip(transactions, invalid) if bad]


if __name__ == "__main__":
    sol = Solution()
    assert sol.invalidTransactions(
        ["alice,20,800,mtv", "alice,50,100,beijing"]
    ) == ["alice,20,800,mtv", "alice,50,100,beijing"]
    assert sol.invalidTransactions(
        ["alice,20,800,mtv", "alice,50,1200,mtv"]) == ["alice,50,1200,mtv"]
    assert sol.invalidTransactions(
        ["alice,20,800,mtv", "bob,50,1200,mtv"]) == ["bob,50,1200,mtv"]
    print("OK")
