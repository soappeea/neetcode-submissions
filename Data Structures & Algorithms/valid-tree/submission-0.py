class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
       
        # 1. initialize graph using adjacency list
        graph = {i:[] for i in range(n)}
        for v1, v2 in edges:
            graph[v1].append(v2)
            graph[v2].append(v1)
        
        # 2. track visited nodes in graph
        visited = set()

        # 3. DFS to check for cycle
        def dfs(node, par):
            if node in visited:
                return False
            
            visited.add(node)
            # note parent node? if visit that then just continue..?
            for neigh in graph[node]:
                if neigh == par:
                    continue
                if not dfs(neigh, node):
                    return False
            return True

        return dfs(0, -1) and len(visited) == n