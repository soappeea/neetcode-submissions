class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # 1. build adj list from edges
        adj = [[] for _ in range(n)]
        visited = [False] * n
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)


        def dfs(node):
            for nei in adj[node]:
                if not visited[nei]:
                    visited[nei] = True
                    dfs(nei)

        connections = 0
        for node in range(n):
            if not visited[node]:
                visited[node] = True
                dfs(node)
                connections += 1

        return connections
                