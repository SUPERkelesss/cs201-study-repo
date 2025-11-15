# Assignment #A: 递归回溯、🌲 (3/4)

Updated 2203 GMT+8 Nov 3, 2025

2025 fall, Complied by <mark>陈涵绅 化学与分子工程学院</mark>

## 1. 题目

### T51.N皇后

> backtracking, <https://leetcode.cn/problems/n-queens/>

思路：

其实和八皇后差不多，主要这里`check`函数的写法可以改进一下，尽量用空间换时间。注意到这里可以用三个`bitmap`分别储存竖向，主对角线和次对角线上有无皇后的数据。

代码：

```python
class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        ans = []
        board = [['.' for _ in range(n)] for _ in range(n)]
        mem_col = [False for _ in range(n)]
        mem_diag1 = [False for _ in range(2*n-1)]
        mem_diag2 = [False for _ in range(2*n-1)]
        def checking_diag_valid(row, col):
            if mem_col[col] or mem_diag1[col-row+n-1] or mem_diag2[col+row]:
                return False
            return True
        
        def backtracking(remain):
            if remain == 0:
                temp = []
                for item in board:
                    temp.append("".join(item))
                ans.append(temp)
            for index in range(n):
                if checking_diag_valid(n-remain, index):
                    mem_col[index] = True
                    mem_diag1[index+remain-1] = True
                    mem_diag2[index+n-remain] = True
                    board[n-remain][index] = 'Q'
                    backtracking(remain-1)
                    board[n-remain][index] = '.'
                    mem_col[index] = False
                    mem_diag1[index+remain-1] = False
                    mem_diag2[index+n-remain] = False
        
        backtracking(n)
        return ans

```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignmentA.assets/image-20251114180257926.png" alt="image-20251114180257926" style="zoom:50%;" />

---

### M22275: 二叉搜索树的遍历

> <http://cs101.openjudge.cn/practice/22275/>


思路：

先用前序递归找左子树和右子树的分割点，我们知道对于BST，左子树的所有值总是大于右子树，于是我们就可以找到左右子树的分割点，然后传参索引之后递归解决就行。

代码：

```python
class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
def derive_post_traveling(n, pre_order):
    root = TreeNode(pre_order[0])
    def building(node, l_index, r_index):
        if l_index >= r_index:
            return
        split_index = r_index+1
        for i in range(l_index+1, r_index+1):
            if pre_order[i]>node.val:
                split_index = i
                break

        if l_index+1 <= split_index-1:
            node.left = TreeNode(pre_order[l_index+1])
            building(node.left, l_index+1, split_index-1)
        if split_index <= r_index:
            node.right = TreeNode(pre_order[split_index])
            building(node.right, split_index, r_index)

    building(root, 0, n-1)

    post_order = []
    def post_traveling(node):
        if not node:
            return
        post_traveling(node.left)
        post_traveling(node.right)
        post_order.append(node.val)
    post_traveling(root)
    return " ".join(map(str, post_order))

n = int(input())
pre_order = list(map(int, input().split()))
print(derive_post_traveling(n, pre_order))
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignmentA.assets/image-20251114191714600.png" alt="image-20251114191714600" style="zoom:50%;" />

---

### M25145: 猜二叉树（按层次遍历）

<http://cs101.openjudge.cn/practice/25145/>

思路：

跟期中考题思路一摸一样的。

代码：

```python
from collections import deque
class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def guess_BT(mid_order, post_order):
    root = TreeNode(post_order[-1])
    def building(node, mid_le, mid_ri, pos_le, pos_ri):
        root_val = post_order[pos_ri]
        split_index = mid_order.index(root_val)
        left_childs = split_index - mid_le
        right_childs = mid_ri - split_index
        if left_childs > 0:
            node.left = TreeNode(post_order[pos_le+left_childs-1])
            building(node.left, mid_le,split_index-1 , pos_le, pos_le+left_childs-1)
        if right_childs > 0:
            node.right = TreeNode(post_order[pos_le+left_childs+right_childs-1])
            building(node.right,split_index+1 , mid_ri, pos_le+left_childs, pos_ri-1)
    building(root, 0, len(mid_order)-1, 0, len(mid_order)-1)

    queue = deque([root])
    level_order = []
    while queue:
        node = queue.popleft()
        level_order.append(node.val)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return "".join(level_order)

n = int(input())
for _ in range(n):
    mid_order = list(input())
    post_order = list(input())
    print(guess_BT(mid_order, post_order))
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignmentA.assets/image-20251114234747771.png" alt="image-20251114234747771" style="zoom:50%;" />

---

### M04078: 实现堆结构

<http://cs101.openjudge.cn/practice/04078/>

> 要求手搓堆实现。

思路：

其实就是建一个小顶堆。

代码：

```python
class min_heap:
    def __init__(self):
        self.items = []
    def size(self):
        return len(self.items)
    def left(self, i):
        return 2 * i + 1
    def right(self, i):
        return 2 * i + 2
    def parent(self, i):
        return (i - 1) // 2
    def push(self, val):
        self.items.append(val)
        self.sift_up(self.size() - 1)
    def sift_up(self, i):
        while True:
            p = self.parent(i)
            if p<0 or self.items[p] < self.items[i]:
                break
            self.items[i], self.items[p] = self.items[p], self.items[i]
            i = p
    def pop(self):
        self.items[0], self.items[-1] = self.items[-1], self.items[0]
        poping = self.items.pop()
        self.sift_down(0)
        return poping
    def sift_down(self, i):
        while True:
            left = self.left(i)
            right = self.right(i)
            ma = i
            if left < self.size() and self.items[left] < self.items[ma]:
                ma = left
            if right < self.size() and self.items[right] < self.items[ma]:
                ma = right
            if ma == i:
                break
            self.items[i], self.items[ma] = self.items[ma], self.items[i]
            i = ma

queries = int(input())
heap = min_heap()
for _ in range(queries):
    req = list(map(int, input().split()))
    if req[0] == 1:
        heap.push(req[1])
    if req[0] == 2:
        print(heap.pop())
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignmentA.assets/image-20251115150523502.png" alt="image-20251115150523502" style="zoom:50%;" />

---

## 2. 学习总结和个人收获

<mark>如果发现作业题目相对简单，有否寻找额外的练习题目，如“数算2025fall每日选做”、LeetCode、Codeforces、洛谷等网站上的题目。</mark>

这周作业难度有点高，两个tough题都没做出来，其中一个好像还涉及语法树但是我看了半天还是没看明白……对于高阶的树结构还是需要练习。
