from typing import List

class Solution:
    def canTraverseAllPairs(self, nums: List[int]) -> bool:
        n = len(nums)

        if n == 1:
            return True

        if 1 in nums:
            return False

        parent = list(range(n))
        size = [1] * n

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            rootA = find(a)
            rootB = find(b)

            if rootA == rootB:
                return

            if size[rootA] < size[rootB]:
                rootA, rootB = rootB, rootA

            parent[rootB] = rootA
            size[rootA] += size[rootB]

        prime_owner = {}

        for i, num in enumerate(nums):
            factor = 2

            while factor * factor <= num:
                if num % factor == 0:
                    if factor in prime_owner:
                        union(i, prime_owner[factor])
                    else:
                        prime_owner[factor] = i

                    while num % factor == 0:
                        num //= factor

                factor += 1

            if num > 1:
                if num in prime_owner:
                    union(i, prime_owner[num])
                else:
                    prime_owner[num] = i

        root = find(0)

        for i in range(1, n):
            if find(i) != root:
                return False

        return True