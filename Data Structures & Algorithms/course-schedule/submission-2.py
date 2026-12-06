class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        course_schedule = defaultdict(list)

        for i in prerequisites:
            course_schedule[i[1]].append(i[0])
        
        visited = set()
        def dfs(course):
            nonlocal course_schedule
            if len(course_schedule[course]) == 0:
                return True
            if course in visited:
                return False
            visited.add(course)
            for each_course in course_schedule[course]:
                if not dfs(each_course):
                    return False
            visited.remove(course)
            return True


        for i in range(numCourses):
            if not dfs(i):
                return False

        return True