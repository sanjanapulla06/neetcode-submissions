from typing import List

class Solution:
    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: List[List[int]]) -> List[List[int]]:

        new_edges = []

        for i, (u, v, w) in enumerate(edges):
            new_edges.append([u, v, w, i])

        new_edges.sort(key=lambda x: x[2])

        def kruskal(skip=-1, force=-1):
            parent = list(range(n))
            rank = [0] * n

            def find(x):
                if parent[x] != x:
                    parent[x] = find(parent[x])
                return parent[x]

            def union(x, y):
                px = find(x)
                py = find(y)

                if px == py:
                    return False

                if rank[px] < rank[py]:
                    px, py = py, px

                parent[py] = px

                if rank[px] == rank[py]:
                    rank[px] += 1

                return True

            weight = 0
            count = 0

            if force != -1:
                u, v, w, idx = new_edges[force]
                union(u, v)
                weight += w
                count += 1

            for i, (u, v, w, idx) in enumerate(new_edges):
                if i == skip or i == force:
                    continue

                if union(u, v):
                    weight += w
                    count += 1

            if count != n - 1:
                return float('inf')

            return weight

        mst_weight = kruskal()

        critical = []
        pseudo = []

        for i in range(len(new_edges)):

            if kruskal(skip=i) > mst_weight:
                critical.append(new_edges[i][3])

            elif kruskal(force=i) == mst_weight:
                pseudo.append(new_edges[i][3])

        return [critical, pseudo]