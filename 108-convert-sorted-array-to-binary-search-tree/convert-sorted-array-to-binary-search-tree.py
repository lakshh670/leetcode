# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        def build(l,r):
            if l>r:
                return None
            if l==r:
                return TreeNode(nums[l])
            m=l+(r-l)//2
            root=TreeNode(nums[m])
            root.left=build(l,m-1)
            root.right=build(m+1,r)
            return root
        return build(0,len(nums)-1)

        