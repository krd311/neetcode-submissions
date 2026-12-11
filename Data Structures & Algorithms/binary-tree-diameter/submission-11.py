# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        ret = 0

        def dfs(node):
            nonlocal ret 

            if not node:
                return 0

            leftHeight = dfs(node.left)
            rightHeight = dfs(node.right)
            
            dia = leftHeight + rightHeight
            ret = max(ret, dia)
            return 1 + max(leftHeight, rightHeight)
        
        dfs(root)

        return ret