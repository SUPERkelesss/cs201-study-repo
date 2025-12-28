# Assignment #C: 图 (2/4)

Updated 2329 GMT+8 Nov 24, 2025

2025 fall, Complied by <mark>陈涵绅 2400011768</mark>

## 1. 题目

### M909.蛇梯棋

> bfs, <https://leetcode.cn/problems/snakes-and-ladders/>


思路：

这个题数据给的实在太恶心人，初步考虑可以把二维图转化成一维图（因为给的信息就一个到固定索引的指针，这跟图的维度没区别）

之后就是从起点开始`bfs`（其实一开始想错了准备从终点`bfs`，后来想想正反都一样的），之后按`steps`累加并把新的节点加到`queue`里面去

代码：

```python
from collections import deque
class Solution:
    def snakesAndLadders(self, board):
        n = len(board)
        board_linear = [-1 for _ in range(n**2)]
        board.reverse()
        for row_index in range(n):
            row = board[row_index]
            if row_index % 2 != 0:
                row.reverse()
            for col_index in range(n):
                if row[col_index] != -1:
                    board_linear[row_index * n + col_index] = row[col_index] - 1

        def bfs():
            visited = [False for _ in range(n ** 2)]
            visited[0] = True
            queue = deque()
            queue.append(0)
            steps = 0
            while queue:
                level_size = len(queue)
                for _ in range(level_size):
                    cur = queue.popleft()
                    if cur == n**2-1:
                        return steps
                    for dice in range(1,7):
                        next = cur + dice
                        if next >= n**2:
                            continue
                        if board_linear[next] != -1:
                            target = board_linear[next]
                            if not visited[target]:
                                visited[target] = True
                                queue.append(target)
                        else:
                            if not visited[next]:
                                visited[next] = True
                                queue.append(next)
                steps += 1
            return -1

        return bfs()
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

![image-20251127150411056](assignmentC.assets/image-20251127150411056.png)

---

### sy382: 有向图判环 中等

> dfs, topological sort, <https://sunnywhy.com/sfbj/10/3/382>


思路：

其实就是拓扑排序，排序到最后检测图有没有剩余的边就行了。

代码：

```python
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
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignmentC.assets/image-20251127155943561.png" alt="image-20251127155943561" style="zoom:50%;" />

---

### M28046: 词梯

> bfs, <http://cs101.openjudge.cn/practice/28046/>

思路：

表面上考的是`bfs`，实际考的是怎么快速建图，一个一个比肯定`n^2`然后被4000个数据爆掉了。`bfs`其实好写，需要加一个`parent`字典储存沿途的父节点倒序即可。为了避免遍历4000个数据只能转化为遍历其他字母然后查哈希。

代码：

```python
from collections import defaultdict, deque

def shortestPath(words, start, end):
    graph = defaultdict(list)
    word_set = set(words)

    def if_edge(word1, word2):
        flag = 1
        word1_l = list(word1)
        word2_l = list(word2)
        for index in range(4):
            if word1_l[index] != word2_l[index]:
                flag -= 1
            if flag<0:
                return False
        return True

    for word in words:
        chars = list(word)
        for i in range(4):
            original = chars[i]
            for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz':
                if c != original:
                    chars[i] = c
                    neighbor = ''.join(chars)
                    if neighbor in word_set:
                        graph[word].append(neighbor)
            chars[i] = original

    def bfs(start, end):
        queue = deque([start])
        is_visited = {start}
        parent = {start: None}
        while queue:
            size = len(queue)
            for _ in range(size):
                word = queue.popleft()
                if word == end:
                    path = []
                    cur = word
                    while cur is not None:
                        path.append(cur)
                        cur = parent[cur]
                    return " ".join(path[::-1])
                for next in graph[word]:
                    if next not in is_visited:
                        queue.append(next)
                        parent[next] = word
                        is_visited.add(next)
        return "NO"
    return bfs(start, end)

n = int(input())
words = []
for _ in range(n):
    words.append(input())
start, end = input().split()
print(shortestPath(words, start, end))
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignmentC.assets/image-20251127172151497.png" alt="image-20251127172151497" style="zoom:50%;" />

---

### M433.最小基因变化

> bfs, <https://leetcode.cn/problems/minimum-genetic-mutation/description/>

思路：

和上一题基本没区别。

代码

```python
class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: List[str]) -> int:
        from collections import deque,defaultdict
        bank.append(startGene)
        bank_set = set(bank)
        graph = defaultdict(list)
        for gene in bank:
            bases = list(gene)
            for i in range(8):
                orig = bases[i]
                for base in 'ATCG':
                    if base != orig:
                        bases[i] = base
                        neighber = ''.join(bases)
                        if neighber in bank_set:
                            graph[gene].append(neighber)
                bases[i] = orig

        queue = deque([startGene])
        steps = 0
        visited = {startGene}
        while queue:
            length = len(queue)
            for _ in range(length):
                cur_gene = queue.popleft()
                if cur_gene == endGene:
                    return steps
                for next_gene in graph[cur_gene]:
                    if next_gene not in visited:
                        visited.add(next_gene)
                        queue.append(next_gene)
            steps += 1
        return -1
```

代码运行截图<mark>（至少包含有"Accepted"）</mark>

<img src="assignmentC.assets/image-20251127175939812.png" alt="image-20251127175939812" style="zoom:50%;" />

---

### M05443: 兔子与樱花

> Dijkstra, <http://cs101.openjudge.cn/practice/05443/>

思路：

思路倒是比较简单，直接Dijkstra就行，难点在于数据处理什么的比较麻烦，这里为了省时间在函数里全部改成索引传参。

代码

```python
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

```

代码运行截图<mark>（至少包含有"Accepted"）</mark>

<img src="assignmentC.assets/image-20251128090455666.png" alt="image-20251128090455666" style="zoom:50%;" />

---

### M28050: 骑士周游

> dfs, <http://cs101.openjudge.cn/practice/28050/>

思路：

一开始直接暴力搜索，后面发现显然复杂度超了……后面知道这种问题要加一个类似`A*`的启发式搜索，因为只要考虑有解的情况就行，所以有一个类似贪心的过程。

代码：

```python
from collections import defaultdict


def can_tour(n,sr,sc):
    visited = [[False] * n for _ in range(n)]
    graph = defaultdict(list)
    for r in range(n):
        for c in range(n):
            avail = [(r-2, c-1), (r-2, c+1), (r-1, c-2), (r+1, c-2), (r-1, c+2), (r+1, c+2), (r+2, c-1), (r+2, c+1)]
            for tar_r, tar_c in avail:
                if tar_c >= 0 and tar_c < n and tar_r >= 0 and tar_r < n:
                    graph[(r,c)].append((tar_r, tar_c))

    def get_degree(r, c):
        count = 0
        for nr, nc in graph[(r, c)]:
            if not visited[nr][nc]:
                count += 1
        return count

    def backtrack(r, c, count):
        if count == n**2:
            return True

        visited[r][c] = True
        next_moves = []
        for tar_r, tar_c in graph[(r, c)]:
            if not visited[tar_r][tar_c]:
                degree = get_degree(tar_r, tar_c)
                next_moves.append((degree, tar_r, tar_c))
        next_moves.sort()
        for degree, tar_r, tar_c in next_moves:
            if backtrack(tar_r, tar_c, count + 1):
                return True
        visited[r][c] = False
        return False

    return backtrack(sr, sc, 1)

n = int(input())
sr, sc = map(int, input().split())
if can_tour(n,sr,sc):
    print("success")
else:
    print("fail")
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignmentC.assets/image-20251128102319308.png" alt="image-20251128102319308" style="zoom:50%;" />

---

## 2. 学习总结和个人收获

<mark>如果发现作业题目相对简单，有否寻找额外的练习题目，如“数算2025fall每日选做”、LeetCode、Codeforces、洛谷等网站上的题目。</mark>

这几个题感觉都偏技巧性，大部分都是搜索相关，有些模板之间可以相互套用，熟练了一下各种搜索和最短路的写法。

了解了关于启发式搜索的一些算法。
