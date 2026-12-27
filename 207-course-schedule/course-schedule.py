class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        in_deg=[0]*numCourses
        adj=defaultdict(list)
        for u,v in prerequisites:
            adj[v].append(u)
            in_deg[u]+=1
        node_count=0
        q=deque()
        for i in range(numCourses):
            if in_deg[i]==0:
                q.append(i)
        while q:
            node=q.popleft()
            node_count+=1
            for neigh in adj[node]:
                in_deg[neigh]-=1
                if not in_deg[neigh]:
                    q.append(neigh)
        return node_count==numCourses
        