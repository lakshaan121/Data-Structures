from collections import deque
class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        directions = [(0,1), (0,-1), (1,0), (-1,0)]
        list1=deque()
        m=len(mat)
        n=len(mat[0])
        dist=[[-1 for _ in range(n)] for _ in range(m)]
        visited=set()
        for i in range(m):
            for j in range(n):
                if mat[i][j] == 0:
                    list1.append([i,j])
                    dist[i][j]=0
                    visited.add((i,j))
        print(list1)
        while list1:
            i,j=list1.popleft()
            for di,dj in directions:
                ni=i+di
                nj=j+dj
                if ni>=0 and nj>=0 and ni<m and nj<n:
                    if (ni,nj) not in visited:
                        visited.add((ni,nj))
                        dist[ni][nj]=dist[i][j]+1
                        list1.append([ni,nj])
        return dist


        print(dist)


        


