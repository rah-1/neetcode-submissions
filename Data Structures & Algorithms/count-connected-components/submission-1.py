class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        adjList = {i: [] for i in range(n)}
        for v1, v2 in edges:
            adjList[v1].append(v2)
            adjList[v2].append(v1)

        seen = set()
        components = 0

        def dfs(node):
            for neighbor in adjList[node]:
                if neighbor not in seen:
                    seen.add(neighbor)
                    dfs(neighbor)


        for i in range(n):
            if i not in seen:
                seen.add(i)
                dfs(i)
                components += 1

        return components





        