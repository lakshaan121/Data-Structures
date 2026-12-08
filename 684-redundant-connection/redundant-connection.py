class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        adj=[[] for _ in range(len(edges)+1)]
        self.visited=set()
        def dfs(node,target):
            if node==target:
                return True
            self.visited.add(node)
            for neighbour in adj[node]:
                if neighbour not in self.visited:
                    if dfs(neighbour,target):
                        return True
            return False
        for a,b in edges:
            self.visited=set()
            if dfs(a,b):
                print(adj)
                return [a,b]
            adj[a].append(b)
            adj[b].append(a)
            
        

        


