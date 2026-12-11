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
            # traverse through the tree and see if node.val is between p and q
            if p.val <= node.val <= q.val or (q.val <= node.val <= p.val):
                return node
            
            # if both are less than node.val, go to the left tree
            if p.val < node.val and (q.val < node.val):
                return dfs(node.left, p ,q)
        
            # if both are greater than node.val, go to the right tree
            if p.val > node.val and (q.val > node.val):
                return dfs(node.right, p, q)

        return dfs(root, p, q)