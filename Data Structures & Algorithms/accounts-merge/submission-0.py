class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:

        parent = list(range(len(accounts)))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            root_a = find(a)
            root_b = find(b)

            if root_a != root_b:
                parent[root_b] = root_a

        email_owner = {}

        for i, account in enumerate(accounts):
            for email in account[1:]:
                if email in email_owner:
                    union(i, email_owner[email])
                else:
                    email_owner[email] = i

        merged = {}

        for email, owner in email_owner.items():
            root = find(owner)

            if root not in merged:
                merged[root] = []

            merged[root].append(email)

        result = []

        for root, emails in merged.items():
            name = accounts[root][0]
            result.append([name] + sorted(emails))

        return result