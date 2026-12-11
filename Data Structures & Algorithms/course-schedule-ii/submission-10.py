class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        prereqs = defaultdict(list)
        indegrees = dict()

        for i in range(numCourses):
            indegrees[i] = 0

        # a - > b
        for course, prereq in prerequisites:
            prereqs[prereq].append(course)
            indegrees[course] += 1
        
        q = deque()
        for course in indegrees:
            if indegrees[course] == 0:
                q.append(course)

        ret = []

        while q:
            curr = q.popleft()
            ret.append(curr)
            for course in prereqs[curr]:
                indegrees[course] -= 1
                if indegrees[course] == 0:
                    q.append(course)

        for course in indegrees:
            if indegrees[course] > 0:
                return []

        return ret