# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        def height(node):
            if node is None:
                return 0
            return 1+max(height(node.left),height(node.right))
        if root is None:
            return True
        check1=self.isBalanced(root.left) and self.isBalanced(root.right)
        check2=abs(height(root.right)-height(root.left))<=1
        return check1 and check2
        
        
        