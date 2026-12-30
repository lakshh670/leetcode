class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        par=[i for i in range(len(edges)+1)]
        rank=[1]*(len(edges)+1)
        def find_par(u):

            if par[u]==u:
                return u
            par[u]=find_par(par[u])
            return par[u]
        def union(u,v):
            ulp_u,ulp_v=find_par(par[u]),find_par(par[v])
            if ulp_u==ulp_v:
                return
            if rank[ulp_u]>rank[ulp_v]:
                par[ulp_v]=ulp_u
            elif rank[ulp_v]>rank[ulp_u]:
                par[ulp_u]=ulp_v
            else:
                par[ulp_u]=ulp_v
                rank[ulp_v]+=rank[ulp_u]
        for u,v in edges:
            if find_par(u)==find_par(v):
                return [u,v]
            union(u,v)



        