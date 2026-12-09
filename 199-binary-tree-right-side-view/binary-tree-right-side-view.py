# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        level,tree=[],[]
        ans=[]
        q=deque()
        if root:
            q.append(root)
            q.append(None)
        while q:
            node=q.popleft()
            if node:
                level.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
                
            else:
                tree.append(level)
                level=[]
                if q:
                    q.append(None)
        for level in tree:
            ans.append(level[-1])
        return ans
        