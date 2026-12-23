"""
Merge accounts sharing any email; name plus sorted emails.
Approach: union-find over emails, group by root.
Time: O(n alpha(n)). Space: O(n).
"""
from typing import List
class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        parent={}; owner={}
        def find(x):
            parent.setdefault(x,x)
            while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
            return x
        for acc in accounts:
            for e in acc[1:]:
                owner[e]=acc[0]
                ra,rb=find(acc[1]),find(e)
                if ra!=rb: parent[rb]=ra
        groups={}
        for e in owner: groups.setdefault(find(e),[]).append(e)
        return [[owner[g[0]]]+sorted(g) for g in groups.values()]
if __name__=="__main__":
    s=Solution()
    got=s.accountsMerge([["John","johnsmith@mail.com","john_newyork@mail.com"],["John","johnsmith@mail.com","john00@mail.com"],["Mary","mary@mail.com"],["John","johnnybravo@mail.com"]])
    exp=[["John","john00@mail.com","john_newyork@mail.com","johnsmith@mail.com"],["Mary","mary@mail.com"],["John","johnnybravo@mail.com"]]
    assert sorted(got)==sorted(exp)
    print("OK")
