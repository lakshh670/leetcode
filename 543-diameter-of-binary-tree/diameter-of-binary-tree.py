# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        # TLE: Every node is visited twice(O(n^2))
        # if not root:
        #         return 0
        
        # def height(root):
            
        #     if root is None:
        #         return 0
        #     return 1+max(height(root.left),height(root.right))
        # diam1=height(root.left)+height(root.right)
        # diam2=max(self.diameterOfBinaryTree(root.left),self.diameterOfBinaryTree(root.right))
        
        # return max(diam1,diam2)

        self.ans=0
        def height(node):
            if not node:
                return 0
            lh=height(node.left)
            rh=height(node.right)
            self.ans=max(self.ans,lh+rh)
            return 1+max(lh,rh)
        height(root)
        return self.ans
        