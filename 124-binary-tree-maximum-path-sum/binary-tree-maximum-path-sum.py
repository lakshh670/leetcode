# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        self.ans=float('-inf')
        def path_sum(node):
            if node is None:
                return 0
            ls=max(0,path_sum(node.left))
            rs=max(0,path_sum(node.right))
            self.ans=max(self.ans,node.val+ls+rs)
            return node.val+max(ls,rs)
        path_sum(root)
        return self.ans

        