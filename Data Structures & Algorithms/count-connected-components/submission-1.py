class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        parent = []

        rank = [0] * (n)
        ret = n
        for i in range(n + 1):
            parent.append(i)

        def find(x):
            if parent[x] == x:
                return x
            elif parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        
        def union(x, y):
            p1, p2 = find(x), find(y)

            if p1 == p2:
                return False
            if rank[p1] > rank[p2]:
                parent[p2] = p1
            elif rank[p1] < rank[p2]:
                parent[p1] = p2
            elif rank[p1] == rank[p2]:
                parent[p2] = p1
                rank[p1] += 1
            return True

        for x, y in edges:
            if union(x,y):
                ret -= 1


        print(parent)
        print(rank)


        return ret