class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # build adj list
        # track indegrees
        # if at the end there are still nodes with indegrees, it is impossible

        indegrees = dict()
        adj = dict()
        visited = 0

        for i in range(numCourses):
            indegrees[i] = 0
            adj[i] = []

        for course, prereq in prerequisites:
            indegrees[course] += 1
            adj[prereq].append(course)
        
        # start queue

        q = deque()

        for i in indegrees:
            if indegrees[i] == 0:
                q.append(i)

        print(q)

        while q:
            node = q.popleft()
            visited += 1

            # decrement neigbbors
            for nei in adj[node]:
                print(nei)
                indegrees[nei] -= 1
                if indegrees[nei] == 0:
                    q.append(nei)
        
        return visited == numCourses

