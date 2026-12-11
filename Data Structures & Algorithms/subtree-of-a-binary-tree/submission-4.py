# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot:
            return True
        
        if not root and subRoot:
            return False

        def isSameTree(s, t):
            if not t and not s:
                return True
            if (t and not s) or (s and not t):
                return False
            if t.val != s.val:
                return False
            if s and t and (s.val == t.val):
                return isSameTree(t.left, s.left) and isSameTree(t.right, s.right)  
              
        if isSameTree(root, subRoot):
            return True
        else:
            return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)



