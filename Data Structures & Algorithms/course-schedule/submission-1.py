class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = defaultdict(list)
        indegrees = defaultdict(int)

        for i in range(numCourses):
            indegrees[i] = 0
            adj[i] = []

        for course, prereq in prerequisites:
            adj[prereq].append(course)
            indegrees[course] += 1

        q = deque()
        coursesTaken = 0

        for i in range(numCourses):
            if indegrees[i] == 0:
                q.append(i)


        while q:
            curr = q.popleft()

            coursesTaken += 1

            for nei in adj[curr]:
                if indegrees[nei] == 0:
                    q.append(nei)
                else:
                    indegrees[nei] -= 1
                    if indegrees[nei] == 0:
                        q.append(nei)
        
        return coursesTaken == numCourses