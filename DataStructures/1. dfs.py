class DFS:
    visited = []

    @staticmethod
    def init(n):
        DFS.visited = [False] * n

    @staticmethod
    def dfs(curr, n, graph):
        ans = curr
        print(curr)
        for x in graph[curr]:
            if not DFS.visited[x]:
                DFS.visited[x] = True
                ans += DFS.dfs(x, n, graph)
        return ans
    
if __name__ == '__main__':
    n = 5
    graph = [[] for _ in range(n)]
    graph[0].append(1)
    graph[0].append(2)
    graph[1].append(3)
    graph[1].append(4)
    graph[3].append(0)
    graph[4].append(2)
    DFS.init(n)
    print(graph)
    print("ans", DFS.dfs(0, n, graph))