# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        ret = 0

        def dfs(node, largest):
            nonlocal ret 

            if not node:
                return
            
            good = True
            if largest > node.val:
                good = False

            if node.val > largest:
                largest = node.val
            
            if good:
                ret += 1

            dfs(node.left, largest)
            dfs(node.right, largest)


        dfs(root, root.val)

        return ret