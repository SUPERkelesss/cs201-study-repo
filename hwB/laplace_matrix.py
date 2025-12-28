class Vertex:
    def __init__(self, index):
        self.index = index
        self.edges = []
    def merge(self, other):
        self.edges.append(other)
        other.edges.append(self)

class Graph:
    def __init__(self, vertices):
        self.vertices = vertices
        self.size = len(vertices)
    def laplace_matrix(self):
        L = [[0 for i in range(self.size)] for j in range(self.size)]
        for item in self.vertices:
            L[item.index][item.index] += len(item.edges)
            for neighbor in item.edges:
                L[item.index][neighbor.index] -= 1
        return L

n, m = map(int, input().split())
vertices = []
for i in range(n):
    vertices.append(Vertex(i))
for _ in range(m):
    a, b = map(int, input().split())
    vertices[a].merge(vertices[b])
G = Graph(vertices)
result = G.laplace_matrix()
for row in result:
    print(" ".join(map(str, row)))


