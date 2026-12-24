class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # detect if there is a cycle. if there is then courses cannot be completed

        # 1. build graph (using adjacency list) where each course points to its prereqs
        preMap = {i: [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            preMap[crs].append(pre)

        # 2. visiting set for curr DFS path tracking
        visiting = set()

        # 3. DFS to determine if there is cycle
        def dfs(crs):
            if crs in visiting:
                # cycle detected
                return False
            if preMap[crs] == []:
                return True
            
            visiting.add(crs)
            for pre in preMap[crs]:
                # check ALL the pre's. if i jsut did return dfs(pre) it would only check FIRST pre. 
                if not dfs(pre):
                    return False

            # course has no more prereqs left, it's safe
            visiting.remove(crs)
            preMap[crs] = []
            return True

        for crs in range(numCourses):
            if not dfs(crs):
                return False 
        
        return True















