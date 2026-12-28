class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        time=0
        q=deque()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==2:
                    q.append((i,j))
        while q:
            has_rotten=False
            for _ in range(len(q)):
                x,y=q.popleft()
                for dx,dy in [(0,1),(1,0),(-1,0),(0,-1)]:
                    if 0<=x+dx<len(grid) and 0<=y+dy<len(grid[0]) and grid[x+dx][y+dy]==1:
                        q.append((x+dx,y+dy))
                        grid[x+dx][y+dy]=2
                        has_rotten=True
            if has_rotten:
                time+=1
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==1:
                    return -1
        return time
        