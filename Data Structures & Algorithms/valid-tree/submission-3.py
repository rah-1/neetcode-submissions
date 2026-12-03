class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        adjList = {i: [] for i in range(n)}
        for v1, v2 in edges:
            adjList[v1].append(v2)
            adjList[v2].append(v1)

        seen = set()

        def dfs(parent, child):
            if child in seen:
                return False

            seen.add(child)

            for n in adjList[child]:
                if n != parent and not dfs(child, n):
                    return False

            return True


        return dfs(-1, 0) and len(seen) == n




            










        