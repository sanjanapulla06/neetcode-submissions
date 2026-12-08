from typing import List
from collections import deque

class Solution:
    def buildMatrix(self, k: int, rowConditions: List[List[int]], colConditions: List[List[int]]) -> List[List[int]]:

        def topoSort(conditions):
            graph = [[] for _ in range(k + 1)]
            indegree = [0] * (k + 1)

            for u, v in conditions:
                graph[u].append(v)
                indegree[v] += 1

            q = deque()

            for i in range(1, k + 1):
                if indegree[i] == 0:
                    q.append(i)

            order = []

            while q:
                node = q.popleft()
                order.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            if len(order) != k:
                return []

            return order

        rowOrder = topoSort(rowConditions)
        colOrder = topoSort(colConditions)

        if not rowOrder or not colOrder:
            return []

        rowPos = {}
        colPos = {}

        for i in range(k):
            rowPos[rowOrder[i]] = i
            colPos[colOrder[i]] = i

        matrix = [[0] * k for _ in range(k)]

        for num in range(1, k + 1):
            r = rowPos[num]
            c = colPos[num]
            matrix[r][c] = num

        return matrix