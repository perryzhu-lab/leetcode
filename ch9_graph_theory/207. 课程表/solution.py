from collections import deque


class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        # 初始化邻接表
        graph = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses
        for i, j in prerequisites:
            graph[j].append(i)
            indegree[i] += 1

        # 初始化队列
        q = deque()
        for k in range(numCourses):
            if indegree[k] == 0:
                q.append(k)

        # 出队并更新入度
        # 统计已经访问过的课程
        visited = 0
        while q:
            course = q.popleft()
            visited += 1
            # 遍历后续课程
            for next_course in graph[course]:
                indegree[next_course] -= 1
                if indegree[next_course] == 0:
                    q.append(next_course)

        return visited == numCourses
