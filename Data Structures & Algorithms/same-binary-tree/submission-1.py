# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        def dfs(t1, t2):
            # if both are none, return true
            if (not t1) and (not t2):
                return True
            # if one is none and the other is not, return false
            if (t1 != None and t2 == None) or (t2 != None and t1 == None):
                return False
            # evaluate values at nodes
            if t1.val != t2.val:
                return False
            # if we have made it this far, check left and right nodes
            return dfs(t1.left, t2.left) and dfs(t2.right, t1.right )
            


        return dfs(p,q)