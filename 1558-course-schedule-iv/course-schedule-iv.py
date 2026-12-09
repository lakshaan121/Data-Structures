class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: list[list[int]], queries: list[list[int]]) -> list[bool]:
        adj=[[]for _ in range(numCourses)]
        i=0
        for a,b in prerequisites:
            adj[a].append(b)
        self.visited=set()
        matrix=[]
        def dfs(node,target):
            if node==target:
                return True
            self.visited.add(node)
            for neighbour in adj[node]:
                if neighbour not in self.visited:
                    if dfs(neighbour,target):
                        return True
            return False
        for a,b in queries:
            if dfs(a,b):
                matrix.append(True)
            else:
                matrix.append(False)
            self.visited=set()
        return matrix