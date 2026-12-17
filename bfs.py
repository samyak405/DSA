from collections import deque

class Graph:

    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v):

        if u not in self.graph:
            self.graph[u] = []

        if v not in self.graph:
            self.graph[v] = []

        self.graph[u].append(v)
        self.graph[v].append(u)

    def bfs(self, start):

        visited = set()
        queue = deque([start])

        visited.add(start)

        while queue:

            node = queue.popleft()
            print(node, end=" ")

            for neighbour in self.graph[node]:

                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append(neighbour)


# Creating Graph
g = Graph()

g.add_edge('A', 'B')
g.add_edge('A', 'C')
g.add_edge('B', 'D')
g.add_edge('B', 'E')
g.add_edge('C', 'F')
g.add_edge('E', 'F')

# BFS Traversal
print("BFS Traversal:")
g.bfs('A')