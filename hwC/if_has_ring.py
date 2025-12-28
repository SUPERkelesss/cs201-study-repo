from collections import  deque
class vertex:
    def __init__(self,index):
        self.index = index
        self.incomes = []

class Graph:
    def __init__(self,vertices):
        self.vertices = vertices
    def size(self):
        return len(self.vertices)
    def get(self,vertex):
        get_list = []
        for item in self.vertices:
            if vertex in item.incomes:
                get_list.append(item)
        return get_list
    def if_ring(self):
        queue = deque()
        for item in self.vertices:
            if not item.incomes:
                queue.append(item)
        while queue:
            item = queue.popleft()
            for income in self.get(item):
                income.incomes.remove(item)
                if not income.incomes:
                    queue.append(income)
        for item in self.vertices:
            if item.incomes:
                return True
        return False

n,m = map(int,input().split())
vertices = []
for i in range(n):
    vertices.append(vertex(i))
for _ in range(m):
    a,b = map(int,input().split())
    vertices[b].incomes.append(vertices[a])
graph = Graph(vertices)
if graph.if_ring():
    print("Yes")
else:
    print("No")