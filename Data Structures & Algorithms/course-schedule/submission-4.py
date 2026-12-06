class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        pre_hashmap = defaultdict(list)
        for each_course in prerequisites:
            pre = each_course[1]
            course = each_course[0]
            pre_hashmap[course].append(pre)
            # {1:[0]}
        visited = set()

        def dfs(course):
            nonlocal pre_hashmap
            if len(pre_hashmap[course]) == 0:
                return True
            if course in visited:
                return False
            visited.add(course)
            for i in pre_hashmap[course]:
                if not dfs(i):
                    return False
            visited.remove(course)
            return True

        for each_course in range(numCourses):
            if not dfs(each_course):
                return False
        return True          
        