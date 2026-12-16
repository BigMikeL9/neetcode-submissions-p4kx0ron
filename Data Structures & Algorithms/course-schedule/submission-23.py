class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj_list = {i: [] for i in range(numCourses)}

        for course, pre in prerequisites:
            adj_list[course].append(pre)

        visiting = set()
        completed = set()

        def dfs(course):
            if course in visiting:
                return False

            if course in completed:
                return True
            
            visiting.add(course)

            for pre in adj_list[course]:
                if dfs(pre) == False:
                    return False

            visiting.remove(course)
            completed.add(course)

            return True

        print(visiting)
        print(completed)

        for i in range(numCourses):
            if dfs(i) == False:
                return False

        return True

