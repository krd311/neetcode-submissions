# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        def dfs(node, p, q):
            if not node:
                return
            
            print(node.val, p.val, q.val)

            if node.val == p.val:
                return p
            elif node.val == q.val:
                return q

            # 3 scenarios: p and q are on either side of node
            # p is parent of q, and q is parent of p.
            # if p is parent of q, return p
            # if q is parent of p, return q
            #if p and q are on either side, return node

            # search either side for p and q

            leftSide = dfs(node.left, p, q)
            rightSide = dfs(node.right, p ,q)

            if leftSide and rightSide:
                return node
            elif leftSide and not rightSide:
                return leftSide
            elif rightSide and not leftSide:
                return rightSide
            else:
                return None





        return dfs(root, p, q)