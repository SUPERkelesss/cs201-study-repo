# Assignment #D: Mock Exam

Updated 1955 GMT+8 Dec 5, 2025

2025 fall, Complied by <mark>陈涵绅 化院</mark>



## 1. 题目

### E02734:十进制到八进制

> <http://cs101.openjudge.cn/practice/02734>

思路：

就是正常的进制转化流程。

代码

```python
def dec_to_oct(n):
    oct = []
    while n > 0:
        oct.append(n % 8)
        n = n // 8
    oct.reverse()
    return int(''.join(map(str, oct)))

n = int(input())
print(dec_to_oct(n))
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignmentD.assets/image-20251207205934334.png" alt="image-20251207205934334" style="zoom:50%;" />

---

### M21509:序列的中位数

> heap, <http://cs101.openjudge.cn/practice/21509>

思路：

动态维护数组的翻版。对顶堆。

代码

```python
import heapq

def mid_of_array(arr):
    n = len(arr)
    minheap = []
    maxheap = []
    heapq.heappush(maxheap, -1 * arr[0])
    print(-1 * maxheap[0])
    for i in range(1, n):
        if arr[i] > -1 * maxheap[0]:
            heapq.heappush(minheap, arr[i])
        else:
            heapq.heappush(maxheap, -1 * arr[i])
        if len(minheap) > len(maxheap):
            t = heapq.heappop(minheap)
            heapq.heappush(maxheap, -1 * t)
        elif len(maxheap) > len(minheap) + 1:
            t = heapq.heappop(maxheap)
            heapq.heappush(minheap, -1 * t)
        if i%2 == 0:
            print(-1 * maxheap[0])

if __name__ == '__main__':
    n = int(input())
    arr = list(map(int, input().split()))
    mid_of_array(arr)
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignmentD.assets/image-20251208135343909.png" alt="image-20251208135343909" style="zoom:50%;" />

---

### M27306: 植物观察

> disjoint set, bfs, <http://cs101.openjudge.cn/practice/27306/>

思路：

二分图上的并查集。

代码

```python
def if_valid(n, req):
    fa = [i for i in range(2 * n)]
    def find(i):
        if fa[i] == i:
            return i
        else:
            fa[i] = find(fa[i])
            return fa[i]
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            fa[ra] = rb
    for pl1, pl2, flag in req:
        if flag == 0:
            union(pl1, pl2)
            union(pl1 + n, pl2 + n)
        elif flag == 1:
            union(pl1, pl2 + n)
            union(pl1 + n, pl2)
        if find(pl1) == find(pl1 + n) or find(pl2) == find(pl2 + n):
            return "NO"
    return "YES"

if __name__ == '__main__':
    n, m = map(int, input().split())
    req = []
    for i in range(m):
        in1, in2, flag = map(int, input().split())
        req.append((in1, in2, flag))
    print(if_valid(n, req))
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignmentD.assets/image-20251208150945916.png" alt="image-20251208150945916" style="zoom:50%;" />

---

### M29740:神经网络

> Topological order, <http://cs101.openjudge.cn/practice/29740/>


思路：

特别麻烦的一道题，要用两次拓扑排序，本身阅读理解也比较难还有很多零碎的条件……

代码

```python
from collections import defaultdict, deque


def if_ring(n, neuro, incomes, outcomes):
    indegree = [len(income) for income in incomes]
    queue = deque()
    count = 0
    for i in range(n):
        if indegree[i] == 0:
            queue.append(i)

    while queue:
        cur = queue.popleft()
        count += 1
        for outcome in outcomes[cur].keys():
            indegree[outcome] -= 1
            if indegree[outcome] == 0:
                queue.append(outcome)

    return count != n

def topo_sorting(n, neuro, incomes, outcomes):
    stat = []
    for i in range(n):
        if incomes[i]:
            stat.append(-neuro[i][1])
        else:
            stat.append(neuro[i][0])

    ends = []
    for i in range(n):
        if not outcomes[i]:
            ends.append(i)

    starts = []
    for i in range(n):
        if not incomes[i]:
            starts.append(i)

    queue = deque(starts)
    indegree = [len(income) for income in incomes]
    while queue:
        item = queue.popleft()
        if stat[item] > 0:
            for outcome, W in outcomes[item].items():
                stat[outcome] += W * stat[item]
        for outcome, W in outcomes[item].items():
            indegree[outcome] -= 1
            if indegree[outcome] == 0:
                queue.append(outcome)

    ans = []
    for end in ends:
        if stat[end] > 0:
            ans.append((end, stat[end]))
    if ans:
        for end, stat_end in ans:
            print(f"{end + 1} {stat_end}")
    else:
        print("NULL")
    return

if __name__ == '__main__':
    n, p = map(int, input().split())
    neuro = []
    for _ in range(n):
        start, U = map(int, input().split())
        neuro.append((start, U))
    incomes = [{} for _ in range(n)]
    outcomes = [{} for _ in range(n)]
    for _ in range(p):
        i, j, W = map(int, input().split())
        i -= 1
        j -= 1
        if j in outcomes[i]:
            incomes[j][i] += W
            outcomes[i][j] += W
        else:
            incomes[j][i] = W
            outcomes[i][j] = W
    if if_ring(n, neuro, incomes, outcomes):
        print("NULL")
    else:
        topo_sorting(n, neuro, incomes, outcomes)
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignmentD.assets/image-20251208191942825.png" alt="image-20251208191942825" style="zoom:50%;" />

---

### T27351:01最小生成树

> mst, <http://cs101.openjudge.cn/practice/27351/>

思路：

其实就是找不连通的区域有多少块。

代码

```python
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
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignmentD.assets/image-20251208222622032.png" alt="image-20251208222622032" style="zoom:50%;" />

---

## 2. 学习总结和收获

> 如果作业题目简单，有否额外练习题目，比如：OJ“计概2025fall每日选做”、CF、LeetCode、洛谷等网站题目。

由于周末得甲流发高烧因此只有周一的时候来得及写写。

月考难度相对比较大，要么用了很高阶的数据结构要么就是题目大段难读。可能还需要加强复习作业中出现过的高阶数据结构。

