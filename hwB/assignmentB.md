# Assignment #B: 图 (1/4)

Updated 2031 GMT+8 Nov 17, 2025

2025 fall, Complied by <mark>陈涵绅 2400011768</mark>

## 1. 题目

### E07218: 献给阿尔吉侬的花束

> bfs, <http://cs101.openjudge.cn/practice/07218/>

思路：

一眼就是从起点开始写`bfs`，本来我是用递归写的，后来考虑到可能RTE就换队列迭代了，然后遍历到终点就可以跳出`return`了更省时间。

代码：

```python
def algino(rows:int, cols:int, mapping:list):
    table = [[0 for _ in range(cols)] for _ in range(rows)]
    for row in range(rows):
        for col in range(cols):
            if mapping[row][col] == '#':
                table[row][col] = -1
            elif mapping[row][col] == 'S':
                starting = (row, col)
            elif mapping[row][col] == 'E':
                ending = (row, col)
    def if_valid(row:int, col:int):
        if row < 0 or col < 0 or row >= rows or col >= cols:
            return False
        if table[row][col] == 0 :
            return True
        return False
    def bfs(row:int, col:int):
        valid_queue = [(row, col, 1)]
        while valid_queue:
            row, col, parent_val = valid_queue.pop(0)
            if if_valid(row, col):
                valid_queue.append((row+1, col, parent_val+1))
                valid_queue.append((row-1, col, parent_val+1))
                valid_queue.append((row, col+1, parent_val+1))
                valid_queue.append((row, col-1, parent_val+1))
                table[row][col] = parent_val
                if row == ending[0] and col == ending[1]:
                    break

    bfs(starting[0], starting[1])
    if table[ending[0]][ending[1]] == 0:
        return "oop!"
    else:
        return table[ending[0]][ending[1]] - 1

n = int(input())
for _ in range(n):
    R, C = map(int, input().split())
    mapping = []
    for i in range(R):
        mapping.append(list(input()))
    print(algino(R, C, mapping))

```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignmentB.assets/image-20251119193033135.png" alt="image-20251119193033135" style="zoom:50%;" />

---

### M27925: 小组队列

> dict, queue, <http://cs101.openjudge.cn/practice/27925/>


思路：

通过字典记录每个组员所在的组，之后用字典记录每一个组最后一个组员的索引，注意处理好散客和`popleft`之后的移动条件。虽然如此但是debug很费解。

代码：

```python
from collections import deque

def requests(group_dict):
    queue = deque()
    last_member_index = {}
    while True:
        req = list(input().split())
        if req[0] == "STOP":
            break

        if req[0] == "ENQUEUE":
            member = int(req[1])
            if member in group_dict:
                group_id = group_dict[member]
                if group_id in last_member_index:
                    insert_index = last_member_index[group_id] + 1
                    queue.insert(insert_index,member)
                    for group, index in list(last_member_index.items()):
                        if index >= insert_index:
                            last_member_index[group] = index + 1
                    last_member_index[group_id] = insert_index
                else:
                    queue.append(member)
                    last_member_index[group_id] = len(queue) - 1
            else:
                queue.append(member)

        if req[0] == "DEQUEUE":
            if queue:
                print(queue.popleft())
                rm_group = []
                for group, index in list(last_member_index.items()):
                    last_member_index[group] -= 1
                    if index <= 0:
                        rm_group.append(group)
                for group in rm_group:
                    del last_member_index[group]

n = int(input())
group_dict = {}
for i in range(n):
    group_list = list(map(int, input().split()))
    for member in group_list:
        group_dict[member] = i
requests(group_dict)
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignmentB.assets/image-20251120001203001.png" alt="image-20251120001203001" style="zoom:50%;" />

---

### M04089: 电话号码

> trie, <http://cs101.openjudge.cn/practice/04089/>

思路：

搓一个字典树`tele_trie`储存电话号码，在定义一个`find_if_begin`函数，只要在对应节点存在结束标记就返回`False`，由于我们只要检测有没有存在就行了，可以直接`return`省时间。

初始用的列表建的字典树，后来`WA`了，以为是内存不够换成字典建了一遍，后来发现应该是忘记检测后面是否是前面的前缀了，需要加一个最后一个子节点是否是叶子节点的条件。

代码：

```python
class tele_trie:
    def __init__(self):
        self.trie = {0: [{}, False]}
        self.index = 0
    def insert(self, tele):
        p = 0
        for s_num in tele:
            i_num = int(s_num)
            if i_num not in self.trie[p][0]:
                self.index += 1
                self.trie[p][0][i_num] = self.index
            p = self.trie[p][0][i_num]
            if p not in self.trie:
                self.trie[p] = [{}, False]
        self.trie[p][1] = True
    def find_if_begin(self, tele):
        p = 0
        for s_num in tele:
            i_num = int(s_num)
            if i_num in self.trie[p][0]:
                p = self.trie[p][0][i_num]
                if self.trie[p][1]:
                    return TrueQ
            else:
                return False
        if self.trie[p]:
            return True
        return False

def find_if_same(tele_list):
    tmp_trie = tele_trie()
    for tele in tele_list:
        if tmp_trie.find_if_begin(tele):
            return True
        tmp_trie.insert(tele)
    return False

t = int(input())
for _ in range(t):
    n = int(input())
    tele_list = []
    for _ in range(n):
        tele_list.append(list(input()))
    if find_if_same(tele_list):
        print("NO")
    else:
        print("YES")
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignmentB.assets/image-20251120165045265.png" alt="image-20251120165045265" style="zoom:50%;" />

---

### M3532.针对图的路径存在性查询I

> disjoint set, <https://leetcode.cn/problems/path-existence-queries-in-a-graph-i/>

思路：

虽说思路是并查集但好像贪心也能做。

代码

```python
class Solution:
    def pathExistenceQueries(self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]) -> List[bool]:
        parent = []
        index = 0
        group = 0
        while index < n :
            start = nums[index]
            stop_val = start + maxDiff
            while index < n and nums[index] <= stop_val:
                parent.append(group)
                stop_val = nums[index] + maxDiff
                index += 1
            group += 1
        
        answer = []
        for query in queries :
            if parent[query[0]] == parent[query[1]]:
                answer.append(True)
            else:
                answer.append(False)

        return answer
```

代码运行截图<mark>（至少包含有"Accepted"）</mark>

<img src="assignmentB.assets/image-20251121022132062.png" alt="image-20251121022132062" style="zoom:50%;" />

---

### M19943: 图的拉普拉斯矩阵

> OOP, graph, implementation, <http://cs101.openjudge.cn/pctbook/E19943/>

> 要求创建Graph, Vertex两个类，建图实现。

思路：

好久没写`OOP`了，不过这个封装的比较少所以写起来比较顺手。

代码

```python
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
```

代码运行截图<mark>（至少包含有"Accepted"）</mark>

<img src="assignmentB.assets/image-20251121083444292.png" alt="image-20251121083444292" style="zoom:50%;" />

---

## 2. 学习总结和个人收获

<mark>如果发现作业题目相对简单，有否寻找额外的练习题目，如“数算2025fall每日选做”、LeetCode、Codeforces、洛谷等网站上的题目。</mark>

这周这几个题目都用到了比较高级的数据结构，几乎每题都需要特别学习复习一下……不过至少对建图有了初步的了解。
