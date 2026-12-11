# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # traversing to the leftmost value brings you to the smallest element
        # in order traversal does this naturally

        count = k
        res = None 

        def inOrder(node):
            if not node:
                return
            
            nonlocal count, res
            
            if node.left:
                inOrder(node.left)

            count -= 1

            if count == 0:
                res = node.val
                return

            if node.right:
                inOrder(node.right)

        inOrder(root)
        return res