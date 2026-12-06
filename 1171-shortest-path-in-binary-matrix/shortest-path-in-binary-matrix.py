from collections import deque
class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        visited=set()
        queue=deque()
        queue.append([0,0])
        m=len(grid)
        n=len(grid[0])
        if grid[0][0]==1 or grid[m-1][n-1]==1:
            return -1
        if m==1 and n==1 and grid[m-1][n-1]==0:
            return 1
        
        distance1 = [[1 for _ in range(len(grid[0]))] for _ in range(len(grid))]
        distance=[(0,1),(1,0),(-1,0),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)]
        while queue:
            i,j=queue.popleft()
            for di,dj in distance:
                ni=i+di
                nj=j+dj
                if (ni<0 or ni>=m or nj<0 or nj>=n) or (grid[ni][nj]!=0) or ((ni,nj) in visited):
                    continue
                else:
                    distance1[ni][nj]=distance1[i][j]+1
                    if ni==m-1 and nj==n-1:
                        print(distance1)
                        return distance1[ni][nj]
                    queue.append([ni,nj])
                    visited.add((ni,nj))
        return -1



