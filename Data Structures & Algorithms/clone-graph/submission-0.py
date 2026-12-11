"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        cloned = dict()

        def search(curr):
            if not curr:
                return 
            if curr in cloned:
                return cloned[curr]
            clone = Node(curr.val)
            cloned[curr] = clone
            for nei in curr.neighbors:
                clone.neighbors.append(search(nei))
                
            return clone
        
        return search(node)

