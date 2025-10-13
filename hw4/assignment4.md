# Assignment #4: Matrix, 链表 & Backtracking

Updated 2226 GMT+8 Sep 29, 2025

2025 fall, Complied by <mark>陈涵绅</mark>

## 1. 题目

### E18161: 矩阵运算

matrices, http://cs101.openjudge.cn/pctbook/E18161/

请使用`@`矩阵相乘运算符。

思路：

一眼OOP，没有numpy只能自己写，查询得到矩阵乘法`@`对应的方法是`__matmul__`，注意类方法`@classmathod`的使用。（结果因为class用的不太熟，return了一个二维数组一直报错，想了半天才改回来）

代码：

```python
class Matrix:
    def __init__(self, data):
        self.data = data
        self.rows = len(data)
        self.cols = len(data[0])

    def __add__(self, other):
        if self.rows == other.rows and self.cols == other.cols:
            result = [[0] * self.cols for _ in range(self.rows)]
            for i in range(self.rows):
                for j in range(self.cols):
                    result[i][j] = self.data[i][j] + other.data[i][j]
        else:
            raise ValueError("incorrect adding")
        return Matrix(result)
    
    def __matmul__(self, other):
        if self.cols == other.rows:
            result = [[0] * other.cols for _ in range(self.rows)]
            for i in range(self.rows):
                for j in range(other.cols):
                    result[i][j] = sum([self.data[i][n] * other.data[n][j] for n in range(self.cols)])
        else:
            raise ValueError("incorrect matmuling")
        return Matrix(result)
    
    def display_matrix(self):
        for row in self.data:
            print(' '.join(map(str, row)))
    
    @classmethod
    def read_matrix(cls):
        rows, cols = map(int, input().split())
        data = []
        for i in range(rows):
            row = list(map(int, input().split()))
            data.append(row)
        return cls(data)

A = Matrix.read_matrix()
B = Matrix.read_matrix()
C = Matrix.read_matrix()
try:
    result = A @ B + C
    result.display_matrix()
except:
    print('Error!')
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignment4.assets/image-20251006131822080.png" alt="image-20251006131822080" style="zoom: 50%;" />

---

### E19942: 二维矩阵上的卷积运算

matrices, http://cs101.openjudge.cn/pctbook/E19942/


思路：

懒得写`class`了，直接读入吧，虽说代码可以用上面那题的

代码：

```python
data = []
core = []
data_rows, data_cols, core_rows, core_cols = map(int,input().split())
for _ in range(data_rows):
    data_row = list(map(int,input().split()))
    data.append(data_row)
for _ in range(core_rows):
    core_row = list(map(int,input().split()))
    core.append(core_row)
result_cols = data_cols - core_cols + 1
result_rows = data_rows - core_rows + 1
result = [[0] * result_cols for _ in range(result_rows)]
for i in range(result_rows):
    for j in range(result_cols):
        convol = 0
        for k in range(core_rows):
            for l in range(core_cols):
                convol += core[k][l] * data[i+k][j+l]
        result[i][j] = convol
for row in result:
    print(' '.join(map(str,row)))
```

一遍过，开心！:happy:

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignment4.assets/image-20251006134130900.png" alt="image-20251006134130900" style="zoom: 50%;" />

---

### M06640: 倒排索引

data structures, http://cs101.openjudge.cn/pctbook/M06640/

思路：

原本考虑建一个很大的`data = []`储存所有数据，后面想了想建个字典就行了，`key`是出现的每个单词，`value`是列表，这样输入的时候就可以按顺序填入了。

结果还要去重，考虑把`value`设成集合

代码：

```python
docs_num = int(input())
index = {}
for doc_id in range(docs_num):
    data = input().split()
    words = int(data.pop(0))
    for word in data:
        if word not in index:
            index[word] = []
        index[word].append(doc_id+1)

query_num = int(input())
for query_id in range(query_num):
    query = input()
    if query in index:
        result = sorted(set(index[query]))
        print(' '.join(map(str,result)))
    else:
        print("NOT FOUND")
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignment4.assets/image-20251006142015713.png" alt="image-20251006142015713" style="zoom: 50%;" />

---

### E160.相交链表

two pinters, https://leetcode.cn/problems/intersection-of-two-linked-lists/

思路：之前见过用哈希做这个题的，但是想要空间复杂度`O(1)`，考虑使用双指针（时间复杂度`O(m+n)`感觉也变相提示了），说明指针经历了两个链表，那么只需呀定义两个指针`p`和`q`，然后遍历两个链表，如果到头了就从另一个链表的头节点开始遍历，最后相遇的那个就是交点。

代码：

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        p = headA
        q = headB
        while p!=q:
            p = p.next if p else headB
            q = q.next if q else headA
        return p
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignment4.assets/image-20251006154751653.png" alt="image-20251006154751653" style="zoom: 50%;" />

---

## 2. 学习总结和个人收获

<mark>如果发现作业题目相对简单，有否寻找额外的练习题目，如“数算2025fall每日选做”、LeetCode、Codeforces、洛谷等网站上的题目。</mark>

虽然这几个题思路不难但是写起来还是很费时间的，课也深入到了数据结构深层次的部分。这几天刷题计划有点停滞，主要还是以整理笔记和看书为主（国庆还要复习别的课），通过视频稍微对后面可能要学的树状结构有了一定的了解。



