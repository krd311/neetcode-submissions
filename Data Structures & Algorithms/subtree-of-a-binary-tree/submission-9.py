# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def sameTree(p, q):
            if not p and not q:
                return True

            if (not p and q) or (p and not q):
                return False
            
            if p.val != q.val:
                return False

            return sameTree(p.left, q.left) and sameTree(p.right, q.right)
        
        def dfs(t1, t2):
            if not t1 and not t2:
                return True

            if (not t1 and t2) or (t1 and not t2):
                return False

            if t1.val == t2.val:
                test = sameTree(t1, t2)

                if test:
                    return True

            return dfs(t1.left, t2) or dfs(t1.right, t2)

        return dfs(root, subRoot)
