from collections import defaultdict, deque

def MST(n, graph):
    vis = {i for i in range(0, n)}
    count = 0
    while vis:
        count += 1
        cur = vis.pop()
        queue = deque([cur])
        while queue:
            to_del = set()
            cur2 = queue.popleft()
            for i in vis:
                if i not in graph[cur2]:
                    to_del.add(i)
            for i in to_del:
                queue.append(i)
                vis.remove(i)
    return count - 1

if __name__ == '__main__':
    n, m = map(int, input().split())
    graph = defaultdict(set)
    for _ in range(m):
        a, b = map(int, input().split())
        a -= 1
        b -= 1
        graph[a].add(b)
        graph[b].add(a)
    print(MST(n, graph))