class Solution:
    def countSubIslands(self, grid1: list[list[int]], grid2: list[list[int]]) -> int:
        m=len(grid2)
        n=len(grid2[0])
        self.flag=True
        count=0
        def f(i,j):
            if i<0 or j<0 or i>=m or j>=n:
                return 
            elif grid2[i][j]!=1:
                return
            if grid1[i][j]!=grid2[i][j]:
                self.flag=False
            grid2[i][j]=3
            f(i+1,j)
            f(i,j+1)
            f(i-1,j)
            f(i,j-1)
        for i in range(m):
            for j in range(n):
                if grid2[i][j]==1:
                    f(i,j)
                    if self.flag:
                        count+=1
                    self.flag=True
        return count
