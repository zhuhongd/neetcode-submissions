class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        final = []
        pre_hashmap = {}
        for i in range(numCourses):
            pre_hashmap[i] = []
        
        for i in prerequisites:
            pre = i[1]
            course = i[0]
            if course in pre_hashmap:
                pre_hashmap[course].append(pre)
        visited = set()
        taken = set()
        def dfs(course):
            # if len(pre_hashmap[course]) == 0:
            #     return True
            if course in visited:
                return False
            if course in taken:
                return True
            visited.add(course)
            for i in pre_hashmap[course]:
                if not dfs(i):
                    return False
            visited.remove(course)

            taken.add(course)
            final.append(course)
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return []
        return list(final)