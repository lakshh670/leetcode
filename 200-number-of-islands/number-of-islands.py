class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        to_visit=set()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]=='1':
                    to_visit.add((i,j))
        q,count=deque(),0
        while to_visit:
            i,j=to_visit.pop()
            q.append((i,j))
            while q:
                x,y=q.popleft()
                for dx,dy in [(1,0),(0,-1),(-1,0),(0,1)]:
                    if 0<=x+dx<len(grid) and 0<=y+dy<len(grid[0]) and grid[x+dx][y+dy]=='1' and (x+dx,y+dy) in to_visit:
                        q.append((x+dx,y+dy))
                        to_visit.remove((x+dx,y+dy))
            count+=1
        return count
        