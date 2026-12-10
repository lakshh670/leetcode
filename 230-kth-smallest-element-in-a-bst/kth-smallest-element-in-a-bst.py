# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        self.x,self.ans=0,None
        def inorder(root):
            if root is None:
                return 
            if self.ans is not None:
                return
            inorder(root.left)
            self.x+=1
            if self.x==k:
                self.ans=root.val
                self.x+=1
                return
            inorder(root.right)
        inorder(root)
        return self.ans
        