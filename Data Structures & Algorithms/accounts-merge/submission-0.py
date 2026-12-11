class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        '''
        - we can say [0] is the root node
        - the emails are nodes that lead up to node
        - use union find to find common parents
        - if two emails have the same parent (name), they belong to the same person
        - maybe we need a parent for each email?
        - if two nodes have same name, try union
        '''
        accounts.sort()

        n = len(accounts)
        rank = [0] * (n + 1)
        parent = []

        ret = []
        print(accounts)

        for i in range(n + 1):
            parent.append(i)

        def find(x):
            if x == parent[x]:
                return x
            if x != parent[x]:
                parent[x] = find(parent[x])
            return parent[x]
        
        def union(x,y):
            p1, p2 = find(x), find(y)

            # if they have the same parent
            if p1 == p2:
                return False
        
            if rank[p1] > rank[p2]:
                parent[p2] = p1
            elif rank[p1] < rank[p2]:
                parent[p1] = p2
            else:
                parent[p2] = p1
                rank[p1] += 1

        emailToAccount = {}
        
        for i in range(len(accounts)):
            name = accounts[i][0]
            emails = accounts[i][1:]

            for email in emails:
                if email not in emailToAccount:
                    emailToAccount[email] = i
                else:
                    union(i, emailToAccount[email])
    
        maps = defaultdict(set)

        for i in range(len(accounts)):
            p = find(i)
            user = accounts[i][0]
            emails = accounts[i][1:]

            for email in emails:
                maps[p].add(email)

        for user in maps:
            entry = []
            entry.append(accounts[user][0])

            for email in maps[user]:
                entry.append(email)
            ret.append(entry)

        return ret
            

            
