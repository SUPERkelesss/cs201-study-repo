from collections import defaultdict, deque
import heapq

def shortestPath(positions, streets, requests):
    INF = 0x3F3F3F3F
    n = len(positions)

    pos_to_index = {}
    for index in range(n):
        pos_to_index[positions[index]] = index
    graph = defaultdict(list)
    for start, ends in streets.items():
        ends_index = []
        for item in ends:
            ends_index.append((pos_to_index[item[0]],item[1]))
        graph[pos_to_index[start]] = ends_index

    def dijkstra(start, end):
        dis = [INF] * (n)
        vis = [False] * (n)
        par = [None] * (n)

        dis[start] = 0
        for i in range(0, n):
            u = 0
            mind = INF
            for j in range(0, n):
                if not vis[j] and dis[j] < mind:
                    u = j
                    mind = dis[j]
            vis[u] = True
            for to, distance in graph[u]:
                if dis[to] > dis[u] + distance:
                    dis[to] = dis[u] + distance
                    par[to] = (u, distance)

        sol = []
        while par[end] is not None:
            sol.append(par[end])
            end = par[end][0]
        return sol[::-1]

    for start, end in requests:
        sol = dijkstra(pos_to_index[start], pos_to_index[end])
        l = len(sol)
        ans = ""
        for item in sol:
            ans += positions[item[0]]
            ans += f"->({item[1]})->"
        ans += end
        print(ans)

P = int(input())
positions = []
for _ in range(P):
    positions.append(input())
Q = int(input())
streets = defaultdict(list)
for _ in range(Q):
    start, end, distance = input().split()
    distance = int(distance)
    streets[start].append((end, distance))
    streets[end].append((start, distance))
R = int(input())
requests = []
for _ in range(R):
    start, end = input().split()
    requests.append((start, end))
shortestPath(positions, streets, requests)
