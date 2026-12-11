"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        
        ret = Node(0)
        retCurr = ret
        curr = head
        visited = dict()

        def deepCopyNode(node):
            if not node:
                return None
            
            if node in visited:
                return visited[node]
            
            visited[node] = Node(node.val)
            visited[node].next = deepCopyNode(node.next)
            visited[node].random = deepCopyNode(node.random)

            return visited[node]

        while curr:
            retCurr.next = deepCopyNode(curr)
            curr = curr.next
            retCurr = retCurr.next    

        return ret.next