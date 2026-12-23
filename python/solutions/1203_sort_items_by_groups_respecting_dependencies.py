"""
Order items so that items of the same group are contiguous and every
beforeItems dependency comes earlier; return [] if impossible.
Approach: give ungrouped items their own groups, topologically sort
items within each group and the groups themselves (Kahn), then
concatenate groups in that order.
Time: O(n + dependencies). Space: O(n + dependencies).
"""
from collections import defaultdict, deque
from typing import List


class Solution:
    def sortItems(self, n: int, m: int, group: List[int],
                  beforeItems: List[List[int]]) -> List[int]:
        group = group[:]
        next_group = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group
                next_group += 1
        group_count = next_group
        item_graph = defaultdict(list)
        item_indeg = [0] * n
        group_graph = defaultdict(set)
        group_indeg = [0] * group_count
        for item, befores in enumerate(beforeItems):
            for before in befores:
                item_graph[before].append(item)
                item_indeg[item] += 1
                gb, gi = group[before], group[item]
                if gb != gi and gi not in group_graph[gb]:
                    group_graph[gb].add(gi)
                    group_indeg[gi] += 1

        def topo(nodes, graph, indeg):
            indeg = indeg[:]
            q = deque([x for x in nodes if indeg[x] == 0])
            order = []
            while q:
                x = q.popleft()
                order.append(x)
                for y in graph[x]:
                    indeg[y] -= 1
                    if indeg[y] == 0:
                        q.append(y)
            return order

        item_order = topo(range(n), item_graph, item_indeg)
        group_order = topo(range(group_count), group_graph, group_indeg)
        if len(item_order) < n or len(group_order) < group_count:
            return []
        by_group = defaultdict(list)
        for item in item_order:
            by_group[group[item]].append(item)
        ans = []
        for g in group_order:
            ans.extend(by_group[g])
        return ans


if __name__ == "__main__":
    sol = Solution()
    group = [-1, -1, 1, 0, 0, 1, 0, -1]
    before = [[], [6], [5], [6], [3, 6], [], [], []]
    order = sol.sortItems(8, 2, group, before)
    assert sorted(order) == list(range(8))
    pos = {item: i for i, item in enumerate(order)}
    for item, befores in enumerate(before):
        for b in befores:
            assert pos[b] < pos[item]
    for g in (0, 1):
        places = sorted(pos[i] for i in range(8) if group[i] == g)
        assert places == list(range(places[0], places[0] + len(places)))
    assert sol.sortItems(
        8, 2, group, [[], [6], [5], [6], [3], [], [4], []]) == []
    print("OK")
