class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        '''
        - we are given a graph that has no cycles
        - we have an edge added from 
        '''
        n = len(edges) # amount of edges present
        rank = [0] * (n + 1)
        parent = []

        for i in range(n + 1):
            parent.append(i) 

        # the parent of x is parent[x]
        def find(x):
            if x == parent[x]:
                return x

            if x != parent[x]:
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
            else:
                parent[p1] = p2
                rank[p2] += 1
            return True

        for edge in edges:
            x, y = edge[0], edge[1]
            if not union(x,y):
                return [x,y]


        return ret

        