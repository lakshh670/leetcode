"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        clones={}
        def dfs(curr):
            if curr in clones:
                return clones[curr]
            node=Node(curr.val)
            clones[curr]=node
            for neigh in curr.neighbors:
                node.neighbors.append(dfs(neigh))
            return node
        return dfs(node)
        