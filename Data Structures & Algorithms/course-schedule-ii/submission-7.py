class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        '''
        The idea is to use Kahn’s Algorithm, which applies BFS to generate a valid topological ordering.
        We first compute the in-degree of every vertex — representing how many incoming edges each vertex has. 
        Then, all vertices with an in-degree of 0 are added to a queue, as they can appear first in the ordering.
        We repeatedly remove a vertex from the queue, add it to our result list, and reduce the in-degree of all its adjacent vertices. 
        If any of those vertices now have an in-degree of 0, they are added to the queue.
        This process continues until the queue is empty, and the resulting order represents one valid topological sort of the graph.
        '''

        # keep a dictionary where the key is the node and the value is the indegree of a node
        # add nodes with indegrees of 0 to a queue
        # while there is a queue, decrement a node's value
        # add notes with in degree of 0 to q, repeat

        indegrees = dict()
        adj = dict()
        res = []


        # start off indegree dict with zeros
        for i in range(numCourses):
            indegrees[i] = 0
            adj[i] = []

        # [a,b] -> b is a prereq of a
        
        for course, prereq in prerequisites:
            indegrees[course] += 1
            adj[prereq].append(course)

        # add courses with an indegree of into the queue
        q = deque()

        for course in indegrees:
            if indegrees[course] == 0:
                q.append(course)

        while q:
            print(q)
            node = q.popleft()
            if indegrees[node] == 0:
                res.append(node)
            # decrement the node's neighbors
            for nei in adj[node]:
                indegrees[nei] -= 1
                if indegrees[nei] == 0:
                    q.append(nei)
            
        if len(res) != numCourses:
            return []
        return res 
            
                
        

            
