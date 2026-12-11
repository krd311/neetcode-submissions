class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if not edges:
            if n == 1:
                return True
            else:
                return False

        adj = defaultdict(list)

        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        visited = set()

        def dfs(node, parent):
            if node not in visited:
                visited.add(node)
            else:
                return False

            for nei in adj[node]:
                if nei != parent:
                    res = dfs(nei, node)
                    if not res:
                        return False

            return True


        return dfs(edges[0][0], -1) and len(visited) == n
