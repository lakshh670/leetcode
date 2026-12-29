class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        pacific,atlantic=set(),set()
        m,n=len(heights),len(heights[0])
        q=deque()
        visit=set()
        for j in range(len(heights[0])):
            pacific.add((0,j))
            q.append((0,j))
            visit.add((0,j))
        for i in range(len(heights)):
            pacific.add((i,0))
            q.append((i,0))
            visit.add((i,0))
        
        while q:
            x,y=q.popleft()
            for dx,dy in [(1,0),(0,1),(-1,0),(0,-1)]:
                if 0<=x+dx<len(heights) and 0<=y+dy<len(heights[0]) and (x+dx,y+dy) not in visit and heights[x+dx][y+dy]>=heights[x][y]:
                    visit.add((x+dx,y+dy))
                    q.append((x+dx,y+dy))
                    pacific.add((x+dx,y+dy))

        q=deque()
        visit=set()
        for j in range(len(heights[0])):
            atlantic.add((m-1,j))
            q.append((m-1,j))
            visit.add((m-1,j))
        for i in range(len(heights)):
            atlantic.add((i,n-1))
            q.append((i,n-1))
            visit.add((i,n-1))
        
        while q:
            x,y=q.popleft()
            for dx,dy in [(1,0),(0,1),(-1,0),(0,-1)]:
                if 0<=x+dx<len(heights) and 0<=y+dy<len(heights[0]) and (x+dx,y+dy) not in visit and heights[x+dx][y+dy]>=heights[x][y]:
                    visit.add((x+dx,y+dy))
                    q.append((x+dx,y+dy))
                    atlantic.add((x+dx,y+dy))
        res=[]
        for i in range(m):
            for j in range(n):
                if (i,j) in pacific and (i,j) in atlantic:
                    res.append((i,j))
        return res

        


        