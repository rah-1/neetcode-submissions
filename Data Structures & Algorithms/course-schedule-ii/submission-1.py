class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        preMap = {i: [] for i in range(numCourses)}
        # adj list mapping prereq->course

        for pair in prerequisites:
            preMap[pair[0]].append(pair[1])


        res = []

        cycles = set()
        seen = set()

        def dfs(crs):
            if crs in cycles:
                return False
            if crs in seen:
                return True

            cycles.add(crs)
            
            for pre in preMap[crs]:
                if not dfs(pre):
                    return False
                    
            cycles.remove(crs)
            seen.add(crs)
            res.append(crs)
            return True

        for k in preMap.keys():
            if not dfs(k):
                return []

        return res
        
        
        