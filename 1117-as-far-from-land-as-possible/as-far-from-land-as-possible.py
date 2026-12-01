from collections import deque
class Solution:
    def maxDistance(self, grid: list[list[int]]) -> int:
        queue=deque()
        visited=set()
        dist=[(1,0),(0,-1),(0,1),(-1,0)]
        max_dist=-1
        m=len(grid)
        n=len(grid[0])
        distance=[[0 for _ in range(n)] for _ in range(m)]
        for i in range(m):
            for j in range(n):
                if grid[i][j]==1:
                    visited.add((i,j))
                    queue.append([i,j])
        if len(queue)==0:
            return -1
        while queue:
            i,j=queue.popleft()
            current_dist=0
            for di,dj in dist:
                ni=i+di
                nj=j+dj
                if ni>=0 and nj>=0 and ni<m and nj<n:
                    if grid[ni][nj]==1 or (ni,nj) in visited:
                        continue
                    else:
                        distance[ni][nj]=distance[i][j]+1
                        queue.append([ni,nj])
                        visited.add((ni,nj))
                else:
                    continue
        max_val = max(max(row) for row in distance)
        if max_val==0:
            return -1
        else:
            return max_val

