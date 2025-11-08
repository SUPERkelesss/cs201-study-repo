# Assignment #7: bfs、🌲

Updated 0851 GMT+8 Oct 21, 2025

2025 fall, Complied by <mark>陈涵绅 2400011768</mark>

## 1. 题目

### M23555: 节省存储的矩阵乘法

> implementation, matrices, http://cs101.openjudge.cn/practice/23555

要求用节省内存的方式实现，不能还原矩阵的方式实现。

思路：

先用字典存下两个矩阵，然后思考一下矩阵乘法的实现，直接超级大循环显然太麻烦。

不妨尝试存哈希表，`mat1`按行用列表储存，`mat2`按列用字典储存构成哈希表，之后双重循环求内积即可。按这种方法计算自然就按最终的要求排列好了。

代码：

```python
def storge_saving_multiply():
    n, m1, m2 = map(int, input().split())
    mat1 = [[] for _ in range(n)]
    mat2 = [dict() for _ in range(n)]
    for _ in range(m1):
        row, col, val = map(int, input().split())
        mat1[row].append((col, val))
    for _ in range(m2):
        row, col, val = map(int, input().split())
        mat2[col][row] = val
    res_mat = [[] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            total = 0
            for k, val_1 in mat1[i]:
                if k in mat2[j]:
                    total += val_1 * mat2[j][k]
            if total != 0:
                res_mat[i].append((j, total))
    for res_row in range(n):
        if res_mat[res_row]:
            for res_col, val in res_mat[res_row]:
                print(res_row, res_col, val)

storge_saving_multiply()
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignment7.assets/image-20251026222158596.png" alt="image-20251026222158596" style="zoom:50%;" />

---

### M102.二叉树的层序遍历

> bfs, https://leetcode.cn/problems/binary-tree-level-order-traversal/


思路：

简单的二叉树应用。通过队列先入先出的原理，递归入左右栈即可做到。

哦不！有点问题，这里输出需要按层数组合，那样我需要用二元对`(node, val)`保存节点和其高度的信息进队列`queue`，然后处理就容易了。

代码：

```python
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        res = []
        queue = [(root, 0)]
        while queue:
            cur_node, lev = queue.pop(0)
            if len(res)-1 < lev:
                res.append([])
            res[lev].append(cur_node.val)
            if cur_node.left:
                queue.append((cur_node.left, lev+1))
            if cur_node.right:
                queue.append((cur_node.right, lev+1))
        return res
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignment7.assets/image-20251026224040639.png" alt="image-20251026224040639" style="zoom:50%;" />

---

### M131.分割回文串

> dp, backtracking, https://leetcode.cn/problems/palindrome-partitioning/

思路：

首先肯定需要一个判断是否回文串的函数。

可以尝试把问题拆解，如果字符串的前几个字符是回文串的画，那么后面的所有字符又变成一个新的回文串问题，这个可以用dp尝试化简。

（画外音：忘记回溯里面的赋值是赋应用了，导致每次`res`的项都会变成当前的`cue_res`的值。。。）

代码：

```python
class Solution:
    def partition(self, s: str) -> List[List[str]]:
        def is_rev(s):
            le = 0
            ri = len(s)-1
            while ri-le>0 :
                if s[le] != s[ri]:
                    return False
                ri -= 1
                le += 1
            return True

        res = []
        cur_res = []

        def backtracking(s):
            if len(s) == 0:
                res.append(cur_res[:])
                return
            for i in range(len(s)):
                s1 = s[0:i+1]
                s2 = s[i+1:len(s)]
                if is_rev(s1):
                    cur_res.append(s1)
                    backtracking(s2)
                    cur_res.pop()
                else:
                    pass
        
        backtracking(s)

        return res
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignment7.assets/image-20251026233103086.png" alt="image-20251026233103086" style="zoom:50%;" />

---

### M200.岛屿数量

> dfs, bfs, https://leetcode.cn/problems/number-of-islands/ 

思路：

判断陆地倒是简单，直接用bfs即可解决。然后把这块陆地删掉，一直递归到都是0为止。

（我后面才意识到这题给的输入使用char存的。。。）

代码

```python
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        x_max = len(grid[0])-1
        y_max = len(grid)-1
        
        def land_to_sea(x, y):
            grid[y][x] = '0'
            if x < x_max and grid[y][x+1] == '1':
                land_to_sea(x+1, y)
            if x > 0 and grid[y][x-1] == '1':
                land_to_sea(x-1, y)
            if y > 0 and grid[y-1][x] == '1':
                land_to_sea(x, y-1)
            if y < y_max and grid[y+1][x] == '1':
                land_to_sea(x, y+1)
        
        count = 0

        for y in range(y_max+1):
            for x in range(x_max+1):
                if grid[y][x] == '1':
                    count += 1
                    land_to_sea(x, y)
        
        return count
```

<mark>（至少包含有"Accepted"）</mark>

<img src="assignment7.assets/image-20251026235551315.png" alt="image-20251026235551315" style="zoom:50%;" />

---

### 1123.最深叶节点的最近公共祖先

> dfs, https://leetcode.cn/problems/lowest-common-ancestor-of-deepest-leaves/

思路：

对二叉树的题目还是思考遍历方式，这里应当采用后序遍历，当准备返回的时候记录当前深度及根节点的值，之后不断对后面的叶子节点进行比较和替换。

读懂题目意思很费解……

代码

```python
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def lcaDeepestLeaves(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        max_dep = 0
        leave_count = 0

        def postorder(cur):
            if not cur:
                return 0, None
            l_dep, l_target = postorder(cur.left)
            r_dep, r_target = postorder(cur.right)
            if l_dep > r_dep:
                return l_dep+1, l_target
            elif l_dep < r_dep:
                return r_dep+1, r_target
            else:
                return l_dep+1, cur
                

        return postorder(root)[1]
        

```

<mark>（至少包含有"Accepted"）</mark>

<img src="assignment7.assets/image-20251027011010568.png" alt="image-20251027011010568" style="zoom:50%;" />



---

## 2. 学习总结和个人收获

<mark>如果发现作业题目相对简单，有否寻找额外的练习题目，如“数算2025fall每日选做”、LeetCode、Codeforces、洛谷等网站上的题目。</mark>

继续深入做了做有关dfs，bfs的题目，感觉图形有关的东西做起来还是挺有意思的，但总感觉有些速率优化的不太好，可能还需要考虑dp算法的加强。



