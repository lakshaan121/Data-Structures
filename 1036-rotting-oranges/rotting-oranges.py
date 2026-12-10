from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        directions=[(0,1),(1,0),(0,-1),(-1,0)]
        m=len(grid)
        n=len(grid[0])
        count=0
        fresh=0
        visited=set()
        queue=deque()
        for i in range(m):
            for j in range(n):
                if grid[i][j]==2:
                    queue.append([i,j])
                    visited.add((i,j))
                elif grid[i][j]==1:
                    fresh+=1
        while queue:
            if fresh==0:
                break
            
            count+=1
            for _ in range(len(queue)):
                i,j=queue.popleft()
                for di,dj in directions:
                    ni=i+di
                    nj=j+dj
                    if ni>=0 and ni<m and nj>=0 and nj<n and ((ni,nj) not in visited):
                        if grid[ni][nj]==1:
                            grid[ni][nj]=2
                            fresh-=1
                            visited.add((ni,nj))
                            queue.append([ni,nj])
        if fresh==0:
            return count
        return -1
                
        

