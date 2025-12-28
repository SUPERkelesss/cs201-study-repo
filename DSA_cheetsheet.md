# DSA Cheatsheet

## 1. 递归

### 1.1 修改递归深度 速率优化

```python
import sys

# 查看默认递归深度
print(sys.getrecursionlimit()) # 默认约1000

# 修改递归深度
sys.setrecursionlimit(1 << 30)
```

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def recursive_function(n):
        return 
```

### 1.2 进制转换

```python
def to_str(n, base):
    # 定义用于转换的字符序列
    convert_string = "0123456789ABCDEF"

    # 基准情形：如果 n 小于基数，则直接返回对应的字符
    if n < base:
        return convert_string[n]
    else:
        # 递归调用：先处理商，再处理余数
        # 通过延迟连接操作，确保结果的顺序是正确的
        return to_str(n // base, base) + convert_string[n % base]
```

### 1.3 fibonacci

```python
def fibonacci(n):
    if n == 1 or n == 2:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)
```

### 1.4 hanoi

```python
def moveOne(numDisk : int, init : str, desti : str):
    print("{}:{}->{}".format(numDisk, init, desti))

#将numDisks个盘子从init杆借助temp杆移至desti杆
def move(numDisks : int, init : str, temp : str, desti : str):
    if numDisks == 1:
        moveOne(1, init, desti)
    else: 
        # 首先将上面的（numDisk-1）个盘子从init杆借助desti杆移至temp杆
        move(numDisks-1, init, desti, temp) 
        
        # 然后将编号为numDisks的盘子从init杆移至desti杆
        moveOne(numDisks, init, desti)
        
        # 最后将上面的（numDisks-1）个盘子从temp杆借助init杆移至desti杆 
        move(numDisks-1, temp, init, desti)
```

### 1.5 全排列

```python
def backtrack(
    state: list[int], choices: list[int], selected: list[bool], res: list[list[int]]
):
    """回溯算法：全排列 II"""
    # 当状态长度等于元素数量时，记录解
    if len(state) == len(choices):
        res.append(list(state))
        return
    # 遍历所有选择
    duplicated = set[int]()
    for i, choice in enumerate(choices):
        # 剪枝：不允许重复选择元素 且 不允许重复选择相等元素
        if not selected[i] and choice not in duplicated:
            # 尝试：做出选择，更新状态
            duplicated.add(choice)  # 记录选择过的元素值
            selected[i] = True
            state.append(choice)
            # 进行下一轮选择
            backtrack(state, choices, selected, res)
            # 回退：撤销选择，恢复到之前的状态
            selected[i] = False
            state.pop()

def permutations_ii(nums: list[int]) -> list[list[int]]:
    """全排列 II"""
    res = []
    backtrack(state=[], choices=nums, selected=[False] * len(nums), res=res)
    return res
```

### 1.6 N皇后

```python
def backtrack():
    """回溯算法：n 皇后"""
    # 当放置完所有行时，记录解
    if row == n:
        res.append([list(row) for row in state])
        return
    # 遍历所有列
    for col in range(n):
        # 计算该格子对应的主对角线和次对角线
        diag1 = row - col + n - 1
        diag2 = row + col
        # 剪枝：不允许该格子所在列、主对角线、次对角线上存在皇后
        if not cols[col] and not diags1[diag1] and not diags2[diag2]:
            # 尝试：将皇后放置在该格子
            state[row][col] = "Q"
            cols[col] = diags1[diag1] = diags2[diag2] = True
            # 放置下一行
            backtrack(row + 1, n, state, res, cols, diags1, diags2)
            # 回退：将该格子恢复为空位
            state[row][col] = "#"
            cols[col] = diags1[diag1] = diags2[diag2] = False

def n_queens(n: int) -> list[list[list[str]]]:
    """求解 n 皇后"""
    # 初始化 n*n 大小的棋盘，其中 'Q' 代表皇后，'#' 代表空位
    state = [["#" for _ in range(n)] for _ in range(n)]
    cols = [False] * n  # 记录列是否有皇后
    diags1 = [False] * (2 * n - 1)  # 记录主对角线上是否有皇后
    diags2 = [False] * (2 * n - 1)  # 记录次对角线上是否有皇后
    res = []
    backtrack(0, n, state, res, cols, diags1, diags2)

    return res
```

### 1.7 gcd

```python
def gcd(m, n):
    while m % n != 0:
        m, n = n, m % n
    return n
```

---

## 2. 查找

## 2.1 二分查找

```python
def bisect(nums: List[int], target: int) -> int:
    """
    1. 123(4)555678
    2. 1234(5)55678
    3. 123455(5)678
    4. 1234555(6)78
    """
    left, right = -1, len(nums)
    
    while left + 1 < right:
        mid = left + (right - left) // 2
        
        if nums[mid] <= target: # <= for 3,4 ; < for 1,2
            left = mid
        elif nums[mid] > target:
            right = mid
    
    # 检查left是否越界，以及是否真的等于target
    if left < len(nums) and nums[left] == target:
        return left # left for 1,3 ; right for 2,4
    return -1
```

---

## 3. 正则表达式

- `.` 任意字符（除换行）
- `^` 字符串开始 `$` 字符串结束
- `*` 前面的字符出现0次或多次 `+` 1次或多次 `?` 0次或1次
- `{n}` n次 `{n,m}` n到m次
- `|` 或
- 通过在 *****、**+** 或 **?** 限定符之后放置 **?**，该表达式从"贪婪"表达式转换为"非贪婪"表达式或者最小匹配
- `[abc]` a/b/c
- `[^abc]` 非a/b/c
- `[a-z]` 小写字母
- `\d` 数字 `[0-9]`
- `\w` 单词字符 `[a-zA-Z0-9_]`

```python
import re

# 匹配成功（开头就是数字）
result = re.match(r'\d+', '123abc')
print(result)          # <re.Match object>
print(result.group())  # '123'

# 匹配失败（开头不是数字）
result = re.match(r'\d+', 'abc123')
print(result)          # None
```

```python
import re

# 在任意位置搜索数字
result = re.search(r'\d+', 'abc 123 def 456')
print(result)          # <re.Match object>
print(result.group())  # '123'（只返回第一个匹配）

# 找不到返回None
result = re.search(r'\d+', 'abcdef')
print(result)          # None
```

```python
import re

# 返回所有数字
result = re.findall(r'\d+', 'a1b22c333d')
print(result)  # ['1', '22', '333']

# 有分组时，只返回分组内容
result = re.findall(r'(\d+)-(\w+)', '123-abc 456-def')
print(result)  # [('123', 'abc'), ('456', 'def')]

# 多个分组返回元组列表
result = re.findall(r'(\d{4})-(\d{2})-(\d{2})', '2024-01-15 and 2023-12-25')
print(result)  # [('2024', '01', '15'), ('2023', '12', '25')]
```

```python
import re

# 基本替换
result = re.sub(r'\d+', 'NUM', 'a1b22c333')
print(result)  # 'aNUMbNUMcNUM'

# 使用函数进行替换
def double(match):
    return str(int(match.group()) * 2)

result = re.sub(r'\d+', double, '1 2 3')
print(result)  # '2 4 6'

# 限制替换次数
result = re.sub(r'\d+', 'X', '1 2 3 4', count=2)
print(result)  # 'X X 3 4'

# 使用反向引用
result = re.sub(r'(\w+) (\w+)', r'\2 \1', 'hello world')
print(result)  # 'world hello'
```

```python
import re

# 按数字分割
result = re.split(r'\d+', 'a1b22c333d')
print(result)  # ['a', 'b', 'c', 'd']

# 包含分隔符（使用分组）
result = re.split(r'(\d+)', 'a1b22c333d')
print(result)  # ['a', '1', 'b', '22', 'c', '333', 'd']

# 限制分割次数
result = re.split(r'\d+', 'a1b22c333d', maxsplit=2)
print(result)  # ['a', 'b', 'c333d']

# 复杂分割：按多个分隔符
result = re.split(r'[,;\s]+', 'a,b;c d')
print(result)  # ['a', 'b', 'c', 'd']
```

```text
1、Email地址：^\w+([-+.]\w+)*@\w+([-.]\w+)*\.\w+([-.]\w+)*$
2、域名：[a-zA-Z0-9][-a-zA-Z0-9]{0,62}(/.[a-zA-Z0-9][-a-zA-Z0-9]{0,62})+/.?
3、 InternetURL：[a-zA-z]+://[^\s]* 或 ^http://([\w-]+\.)+[\w-]+(/[\w-./?%&=]*)?$
4、手机号码：^(13[0-9]|14[5|7]|15[0|1|2|3|5|6|7|8|9]|18[0|1|2|3|5|6|7|8|9])\d{8}$
5、电话号码("XXX-XXXXXXX"、"XXXX-XXXXXXXX"、"XXX-XXXXXXX"、"XXX-XXXXXXXX"、"XXXXXXX"和"XXXXXXXX)：^(\(\d{3,4}-)|\d{3.4}-)?\d{7,8}$
6、国内电话号码(0511-4405222、021-87888822)：\d{3}-\d{8}|\d{4}-\d{7}
7、身份证号(15位、18位数字)：^\d{15}|\d{18}$
8、短身份证号码(数字、字母x结尾)：^([0-9]){7,18}(x|X)?$ 或 ^\d{8,18}|[0-9x]{8,18}|[0-9X]{8,18}?$
9、帐号是否合法(字母开头，允许5-16字节，允许字母数字下划线)：^[a-zA-Z][a-zA-Z0-9_]{4,15}$
10、密码(以字母开头，长度在6~18之间，只能包含字母、数字和下划线)：^[a-zA-Z]\w{5,17}$
11、强密码(必须包含大小写字母和数字的组合，不能使用特殊字符，长度在8-10之间)：^(?=.*\d)(?=.*[a-z])(?=.*[A-Z]).{8,10}$
12、日期格式：^\d{4}-\d{1,2}-\d{1,2}
13、一年的12个月(01～09和1～12)：^(0?[1-9]|1[0-2])$
14 、一个月的31天(01～09和1～31)：^((0?[1-9])|((1|2)[0-9])|30|31)$
```

---

## 4. 排序

### 4.1 插入排序

### 4.2 Shell排序

### 4.3 冒泡排序

### 4.4 快速排序

```python
def quick_sort(arr):
    """快速排序 - 标准递归版"""
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2]  # 选择中间元素作为基准
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return quick_sort(left) + middle + quick_sort(right)

import random
from typing import List

def quick_select(nums: List[int], k: int) -> int:
    """
    找到数组 nums 中第 k 小的元素（k 从 0 开始）
    """
    def partition(left: int, right: int, pivot_index: int) -> int:
        """分区操作，返回基准值的最终位置"""
        pivot_value = nums[pivot_index]
        # 将基准值移到最右边
        nums[pivot_index], nums[right] = nums[right], nums[pivot_index]
        
        store_index = left
        for i in range(left, right):
            if nums[i] < pivot_value:
                nums[store_index], nums[i] = nums[i], nums[store_index]
                store_index += 1
        
        # 将基准值移到正确位置
        nums[right], nums[store_index] = nums[store_index], nums[right]
        return store_index
    
    def select(left: int, right: int, k_smallest: int) -> int:
        """递归选择"""
        if left == right:
            return nums[left]
        
        # 随机选择基准值
        pivot_index = random.randint(left, right)
        
        # 分区并获取基准值的最终位置
        pivot_index = partition(left, right, pivot_index)
        
        if k_smallest == pivot_index:
            return nums[k_smallest]
        elif k_smallest < pivot_index:
            return select(left, pivot_index - 1, k_smallest)
        else:
            return select(pivot_index + 1, right, k_smallest)
    
    return select(0, len(nums) - 1, k)
```

### 4.5 选择排序

### 4.6 归并排序

```python
def merge_sort(arr):
    """归并排序 - 标准递归版"""
    if len(arr) <= 1:
        return arr
    
    # 分割
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    # 合并
    return merge(left, right)

def merge(left, right):
    """合并两个有序数组"""
    result = []
    i = j = 0
    
    # 比较两个数组的元素，依次将较小的加入结果
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
            # count += i 计算逆序对个数
    
    # 添加剩余元素
    result.extend(left[i:])
    result.extend(right[j:])
    
    return result
```

---

## 5. 线性结构

### 5.1 链表

```python
class ListNode:
    """链表节点类"""
    def __init__(self, val: int):
        self.val: int = val               # 节点值
        self.next: ListNode | None = None # 指向下一节点的引用
```

#### 5.1.1 相交链表

```python
def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
    p = headA
    q = headB
    while p!=q:
        p = p.next if p else headB
        q = q.next if q else headA
    return p
```

#### 5.1.2 链表反转

```python
def reverse_linked_list(head: ListNode) -> ListNode:
    prev = None
    curr = head
    while curr is not None:
        next_node = curr.next  # 暂存当前节点的下一个节点
        curr.next = prev       # 将当前节点的下一个节点指向前一个节点
        prev = curr            # 前一个节点变为当前节点
        curr = next_node       # 当前节点变更为原先的下一个节点
    return prev
```

#### 5.1.3 查找中点

```python
def find_middle_node(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow
```

#### 5.1.4 有序链表合并

```python
 def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy
        
        while list1 and list2:
            if list1.val <= list2.val:
                curr.next = list1
                list1 = list1.next
            else:
                curr.next = list2
                list2 = list2.next
            curr = curr.next
            
        curr.next = list1 if list1 else list2
        return dummy.next
```

## 5.2 栈

### 5.2.1 括号匹配

### 5.2.2 后缀表达式

```python
def infixToPostfix(infixexpr):
    prec = {}
    prec["*"] = 3
    prec["/"] = 3
    prec["+"] = 2
    prec["-"] = 2
    prec["("] = 1
    opStack = [] # Stack()
    postfixList = []
    tokenList = infixexpr.split()

    for token in tokenList:
        if token in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" or token in "0123456789":
            postfixList.append(token)
        elif token == '(':
            #opStack.push(token)
            opStack.append(token)
        elif token == ')':
            topToken = opStack.pop()
            while topToken != '(':
                postfixList.append(topToken)
                topToken = opStack.pop()
        else:
            #while (not opStack.is_empty()) and (prec[opStack.peek()] >= prec[token]):
            while opStack and (prec[opStack[-1]] >= prec[token]):
                postfixList.append(opStack.pop())
            #opStack.push(token)
            opStack.append(token)

    #while not opStack.is_empty():
    while opStack:
        postfixList.append(opStack.pop())
    return " ".join(postfixList)
```

#### 5.2.3 单调栈

```python
def monotonic_stack_template(nums):
    """单调栈基本模板 - 寻找下一个更大元素"""
    n = len(nums)
    result = [-1] * n  # 默认值为-1，表示没有更大的元素
    stack = []  # 单调递减栈（栈底到栈顶递减）
    
    for i in range(n):
        # 当前元素比栈顶大时，说明找到了栈顶元素的下一个更大元素
        while stack and nums[stack[-1]] < nums[i]:
            idx = stack.pop()
            result[idx] = nums[i]
        
        # 将当前索引入栈
        stack.append(i)
    
    return result
```

### 5.3 队列

#### 5.3.1 单调队列

```python
from collections import deque

def monotonic_queue_template(nums, k):
    """
    单调队列基本模板 - 滑动窗口最大值
    nums: 输入数组
    k: 窗口大小
    """
    n = len(nums)
    if n == 0 or k == 0:
        return []
    deq = deque()  # 存储索引的单调递减队列
    result = []
    for i in range(n):
        # 1. 移除窗口外的元素（从队头）
        if deq and deq[0] <= i - k:
            deq.popleft()
        # 2. 维护队列单调递减（从队尾）
        while deq and nums[deq[-1]] < nums[i]:
            deq.pop()
        # 3. 当前索引入队尾
        deq.append(i)
        # 4. 记录窗口最大值（从队头取）
        if i >= k - 1:
            result.append(nums[deq[0]])
    
    return result
```

---

## 6. Tree

```python
class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
 
class Node: 
	def __init__(self, data): 
		self.data = data 
		self.firstChild = None
		self.nextSibling = None
# 添加节点
def add_child(parent, data):
 new_node = Node(data)
 if not parent.firstChild:
     parent.firstChild = new_node
 else:
     child = parent.firstChild
     while child.nextSibling:
         child = child.nextSibling
     child.nextSibling = new_node
 return new_node
```

### 6.1 遍历

```python
def level_order(root):
 if not root:
     return
 q = deque([root])
 while q:
     node = q.popleft()
     print(node.data, end=' ')
     child = node.firstChild
     while child:
         q.append(child)
         child = child.nextSibling

def preorder(node):
 if node is None:
     return
 print(node.data, end=' ')
 preorder(node.firstChild)
 preorder(node.nextSibling)
```

```python
def preorder_traversal(root: TreeNode) -> list:
    """迭代前序遍历"""
    if not root:
        return []
    
    result = []
    stack = [root]
    
    while stack:
        node = stack.pop()
        result.append(node.val)
        
        # 右子树先入栈，左子树后入栈
        # 这样左子树会先出栈被处理
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    
    return result

def inorder_traversal(root: TreeNode) -> list:
    """迭代中序遍历"""
    result = []
    stack = []
    node = root
    
    while node or stack:
        # 一路向左，压入栈中
        while node:
            stack.append(node)
            node = node.left
        
        # 弹出节点并访问
        node = stack.pop()
        result.append(node.val)  # 访问节点
        
        # 转向右子树
        node = node.right
    
    return result

def postorder_traversal_two_stacks(root: TreeNode) -> list:
    """双栈法后序遍历"""
    if not root:
        return []
    
    stack1 = [root]
    stack2 = []
    result = []
    
    while stack1:
        node = stack1.pop()
        stack2.append(node)  # 将节点压入第二个栈
        
        # 左子树先入栈，这样右子树会先被处理
        if node.left:
            stack1.append(node.left)
        if node.right:
            stack1.append(node.right)
    
    # 从第二个栈弹出就是后序顺序
    while stack2:
        result.append(stack2.pop().val)
    
    return result
```

### 6.2 高度

```python
def tree_height(root):
    if not root:  # 空树的高度为 0
        return 0
    
    left_height = tree_height(root.left)  # 左子树的高度
    right_height = tree_height(root.right)  # 右子树的高度
    
    return max(left_height, right_height) + 1  # 树的高度是左右子树最大高度加 1
```

### 6.3 建树

### 6.4 BST

```python
def find_min(root):
    if not root.left:
        return root.val
    return find_min(root.left)

def find_max(root):
    if not root.right:
        return root.val
    return find_max(root.right)

def insert(root, val):
    if not root:
        return TreeNode(val)
    if val < root.val:
        root.left = insert(root.left, val)
    elif val > root.val:
        root.right = insert(root.right, val)
    return root
```

### 6.5 AVL二叉平衡树

```python
#求节点数 N_k = N_k-1 + N_k-2 + 1
# 0, 1, 2, 4, ...
```

```python
class TreeNode:
    """AVL 树节点类"""
    def __init__(self, val: int):
        self.val: int = val                 # 节点值
        self.height: int = 0                # 节点高度
        self.left: TreeNode | None = None   # 左子节点引用
        self.right: TreeNode | None = None  # 右子节点引用
    def height(self, node: TreeNode | None) -> int:
        """获取节点高度"""
        # 空节点高度为 -1 ，叶节点高度为 0
        if node is not None:
            return node.height
        return -1
    def update_height(self, node: TreeNode | None):
        """更新节点高度"""
        # 节点高度等于最高子树高度 + 1
        node.height = max([self.height(node.left), self.height(node.right)]) + 1
    def balance_factor(self, node: TreeNode | None) -> int:
        """获取平衡因子"""
        # 空节点平衡因子为 0
        if node is None:
            return 0
        # 节点平衡因子 = 左子树高度 - 右子树高度
        return self.height(node.left) - self.height(node.right)
    def right_rotate(self, node: TreeNode | None) -> TreeNode | None:
        """右旋操作"""
        child = node.left
        grand_child = child.right
        # 以 child 为原点，将 node 向右旋转
        child.right = node
        node.left = grand_child
        # 更新节点高度
        self.update_height(node)
        self.update_height(child)
        # 返回旋转后子树的根节点
        return child
    def left_rotate(self, node: TreeNode | None) -> TreeNode | None:
        """左旋操作"""
        child = node.right
        grand_child = child.left
        # 以 child 为原点，将 node 向左旋转
        child.left = node
        node.right = grand_child
        # 更新节点高度
        self.update_height(node)
        self.update_height(child)
        # 返回旋转后子树的根节点
        return child
    def rotate(self, node: TreeNode | None) -> TreeNode | None:
        """执行旋转操作，使该子树重新恢复平衡"""
        # 获取节点 node 的平衡因子
        balance_factor = self.balance_factor(node)
        # 左偏树
        if balance_factor > 1:
            if self.balance_factor(node.left) >= 0:
                # 右旋
                return self.right_rotate(node)
            else:
                # 先左旋后右旋
                node.left = self.left_rotate(node.left)
                return self.right_rotate(node)
        # 右偏树
        elif balance_factor < -1:
            if self.balance_factor(node.right) <= 0:
                # 左旋
                return self.left_rotate(node)
            else:
                # 先右旋后左旋
                node.right = self.right_rotate(node.right)
                return self.left_rotate(node)
        # 平衡树，无须旋转，直接返回
        return node
    def insert(self, val):
        """插入节点"""
        self._root = self.insert_helper(self._root, val)

    def insert_helper(self, node: TreeNode | None, val: int) -> TreeNode:
        """递归插入节点（辅助方法）"""
        if node is None:
            return TreeNode(val)
        # 1. 查找插入位置并插入节点
        if val < node.val:
            node.left = self.insert_helper(node.left, val)
        elif val > node.val:
            node.right = self.insert_helper(node.right, val)
        else:
            # 重复节点不插入，直接返回
            return node
        # 更新节点高度
        self.update_height(node)
        # 2. 执行旋转操作，使该子树重新恢复平衡
        return self.rotate(node)
    
    def remove(self, val: int):
        """删除节点"""
        self._root = self.remove_helper(self._root, val)

    def remove_helper(self, node: TreeNode | None, val: int) -> TreeNode | None:
        """递归删除节点（辅助方法）"""
        if node is None:
            return None
        # 1. 查找节点并删除
        if val < node.val:
            node.left = self.remove_helper(node.left, val)
        elif val > node.val:
            node.right = self.remove_helper(node.right, val)
        else:
            if node.left is None or node.right is None:
                child = node.left or node.right
                # 子节点数量 = 0 ，直接删除 node 并返回
                if child is None:
                    return None
                # 子节点数量 = 1 ，直接删除 node
                else:
                    node = child
            else:
                # 子节点数量 = 2 ，则将中序遍历的下个节点删除，并用该节点替换当前节点
                temp = node.right
                while temp.left is not None:
                    temp = temp.left
                node.right = self.remove_helper(node.right, temp.val)
                node.val = temp.val
        # 更新节点高度
        self.update_height(node)
        # 2. 执行旋转操作，使该子树重新恢复平衡
        return self.rotate(node)
```

### 6.6 AST抽象语法树

```python
# 加减乘除树
def buildParseTree(fpexp):
    fplist = fpexp.split()
    pStack = Stack()
    eTree = BinaryTree('')
    pStack.push(eTree)
    currentTree = eTree

    for i in fplist:
        if i == '(':
            currentTree.insertLeft('')
            pStack.push(currentTree)
            currentTree = currentTree.getLeftChild()
        elif i not in '+-*/)':
            currentTree.setRootVal(int(i))
            parent = pStack.pop()
            currentTree = parent
        elif i in '+-*/':
            currentTree.setRootVal(i)
            currentTree.insertRight('')
            pStack.push(currentTree)
            currentTree = currentTree.getRightChild()
        elif i == ')':
            currentTree = pStack.pop()
        else:
            raise ValueError("Unknown Operator: " + i)
    return eTree
```

### 6.7 Huffman编码树

```python
class Node:
    def __init__(self, weight, char=None):
        self.weight = weight
        self.char = char
        self.left = None
        self.right = None

    def __lt__(self, other):
        if self.weight == other.weight:
            return self.char < other.char
        return self.weight < other.weight

def huffman_encoding(char_freq):
    heap = [Node(freq, char) for char, freq in char_freq.items()]
    heapq.heapify(heap)

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = Node(left.weight + right.weight, min(left.char, right.char))
        merged.left = left
        merged.right = right
        heapq.heappush(heap, merged)

    return heap[0]

def external_path_length(node, depth=0):
    if node is None:
        return 0
    if node.left is None and node.right is None:
        return depth * node.weight
    return (external_path_length(node.left, depth + 1) +
            external_path_length(node.right, depth + 1))
```

### 6.8 树状数组

```python
# Binary Indexed Tree

def bit_sum(BIT, i):
    """计算树状数组 BIT 从索引 1 到 i 的前缀和"""
    s = 0
    while i > 0:
        s += BIT[i]
        i -= i & (-i)  # 回溯至祖先节点
    return s


def bit_update(BIT, i, v):
    """在树状数组 BIT 中更新索引 i 处的值 v"""
    while i < len(BIT):
        BIT[i] += v
        i += i & (-i)  # 回溯至祖先节点


# Constructs and returns a Binary Indexed Tree for given array of size n.
def construct(arr, n):
    BIT = [0] * (n + 1)
    for i in range(n):  # Store the actual values in BIT[] using bit_update()
        bit_update(BIT, i + 1, arr[i])

    return BIT

# 注意树状数组是从1开始的
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
BIT = construct(arr, len(arr))
print(f'BIT: ', *BIT)
print("Sum of elements in arr[0..5] is " + str(bit_sum(BIT, 5)))
arr[3] += 6
bit_update(BIT, 3, 6)
print(f'BIT: ', *BIT)
print("Sum of elements in arr[0..5]" +
      " after update is " + str(bit_sum(BIT, 5)))
```

```python
class BITInversion:
    """树状数组求逆序对模板"""
    
    @staticmethod
    def count_inversions(nums: list) -> int:
        """
        统计逆序对数量（每个元素后面比它小的元素个数）
        """
        if not nums:
            return 0
        # 离散化
        sorted_nums = sorted(set(nums))
        rank_map = {v: i+1 for i, v in enumerate(sorted_nums)}
        
        n = len(sorted_nums)
        bit = BIT(n)
        result = 0
        # 从右到左遍历
        for num in reversed(nums):
            rank = rank_map[num]
            # 查询后面有多少比当前小的
            result += bit.query(rank - 1)
            # 更新当前元素
            bit.update(rank, 1)
        
        return result
```

### 6.9 Trie

```python
class trie:
    def __init__(self):
        self.nex = [[0 for i in range(26)] for j in range(100000)]
        self.cnt = 0
        self.exist = [False] * 100000  # 该结点结尾的字符串是否存在

    def insert(self, s):  # 插入字符串
        p = 0
        for i in s:
            c = ord(i) - ord("a")
            if not self.nex[p][c]:
                self.cnt += 1
                self.nex[p][c] = self.cnt  # 如果没有，就添加结点
            p = self.nex[p][c]
        self.exist[p] = True

    def find(self, s):  # 查找字符串
        p = 0
        for i in s:
            c = ord(i) - ord("a")
            if not self.nex[p][c]:
                return False
            p = self.nex[p][c]
        return self.exist[p]
```

---

## 7. 堆

```python
heapq.heappush(max_heap, flag * 1)
val = flag * heapq.heappop(max_heap) # 1
heapq.heapify(min_heap)
```

### 7.1 手搓

```python
def left(self, i: int) -> int:
    return 2 * i + 1

def right(self, i: int) -> int:
    return 2 * i + 2

def parent(self, i: int) -> int:
    return (i - 1) // 2  # 向下整除
def push(self, val: int):
    # 添加节点
    self.max_heap.append(val)
    # 从底至顶堆化
    self.sift_up(self.size() - 1)

def sift_up(self, i: int):
    """从节点 i 开始，从底至顶堆化"""
    while True:
        # 获取节点 i 的父节点
        p = self.parent(i)
        # 当“越过根节点”或“节点无须修复”时，结束堆化
        if p < 0 or self.max_heap[i] <= self.max_heap[p]:
            break
        # 交换两节点
        self.swap(i, p)
        # 循环向上堆化
        i = p
def pop(self) -> int:
    # 判空处理
    if self.is_empty():
        raise IndexError("堆为空")
    # 交换根节点与最右叶节点（交换首元素与尾元素）
    self.swap(0, self.size() - 1)
    # 删除节点
    val = self.max_heap.pop()
    # 从顶至底堆化
    self.sift_down(0)
    # 返回堆顶元素
    return val

def sift_down(self, i: int):
    """从节点 i 开始，从顶至底堆化"""
    while True:
        # 判断节点 i, l, r 中值最大的节点，记为 ma
        l, r, ma = self.left(i), self.right(i), i
        if l < self.size() and self.max_heap[l] > self.max_heap[ma]:
            ma = l
        if r < self.size() and self.max_heap[r] > self.max_heap[ma]:
            ma = r
        # 若节点 i 最大或索引 l, r 越界，则无须继续堆化，跳出
        if ma == i:
            break
        # 交换两节点
        self.swap(i, ma)
        # 循环向下堆化
        i = ma
```

```python
def __init__(self, nums: list[int]):
    """构造方法，根据输入列表建堆"""
    # 将列表元素原封不动添加进堆
    self.max_heap = nums
    # 堆化除叶节点以外的其他所有节点
    for i in range(self.parent(self.size() - 1), -1, -1):
        self.sift_down(i)
```

### 7.2 对顶堆

```python
import heapq

class SimpleDualHeap:
    """简化版对顶堆（面试常用）"""
    def __init__(self):
        self.max_heap = []  # 较小的一半（大顶堆）
        self.min_heap = []  # 较大的一半（小顶堆）
    
    def add(self, num):
        # 先加入大顶堆
        heapq.heappush(self.max_heap, -num)
        
        # 平衡：确保大顶堆的最大值 <= 小顶堆的最小值
        if self.min_heap and -self.max_heap[0] > self.min_heap[0]:
            heapq.heappush(self.min_heap, -heapq.heappop(self.max_heap))
        
        # 调整大小：大顶堆大小 >= 小顶堆大小
        if len(self.max_heap) < len(self.min_heap):
            heapq.heappush(self.max_heap, -heapq.heappop(self.min_heap))
        elif len(self.max_heap) > len(self.min_heap) + 1:
            heapq.heappush(self.min_heap, -heapq.heappop(self.max_heap))
    
    def median(self):
        if len(self.max_heap) > len(self.min_heap):
            return -self.max_heap[0]
        return (-self.max_heap[0] + self.min_heap[0]) / 2
```

---

## 8. 并查集

```python
class UnionFind:
    def __init__(self, n):
        self.par = [i for i in range(n)]
        self.rank = [1] * n

    def find(self, x):
        while x != self.par[x]:
            self.par[x] = self.par[self.par[x]]
            x = self.par[x]
        return x

    def union(self, x1, x2):
        p1, p2 = self.find(x1), self.find(x2)
        if p1 == p2:
            return False
        if self.rank[p1] > self.rank[p2]:
            self.par[p2] = p1
            self.rank[p1] += self.rank[p2]
        else:
            self.par[p1] = p2
            self.rank[p2] += self.rank[p1]
        return True
```

### 8.1 带权并查集（二元关系）

```python
class FriendEnemyUnionFind:
    """
    二分关系扩展域并查集
    用于解决朋友/敌人类型问题
    """
    
    def __init__(self, n: int):
        self.n = n
        self.parent = list(range(2 * n + 1))  # 1-based索引
        self.rank = [0] * (2 * n + 1)
    
    def find(self, x: int) -> int
    def union(self, x: int, y: int):
    
    def set_friends(self, x: int, y: int) -> bool:
        """设置x和y为朋友"""
        # 检查是否矛盾：x和y不能是敌人
        if (self.find(x) == self.find(y + self.n) or
            self.find(x + self.n) == self.find(y)):
            return False
        
        # 合并朋友域
        self.union(x, y)
        # 敌人的敌人是朋友
        self.union(x + self.n, y + self.n)
        return True
    
    def set_enemies(self, x: int, y: int) -> bool:
        """设置x和y为敌人"""
        # 检查是否矛盾：x和y不能是朋友
        if self.find(x) == self.find(y):
            return False
        
        # 建立敌人关系
        self.union(x, y + self.n)  # x和y的敌人是朋友
        self.union(x + self.n, y)  # x的敌人和y是朋友
        return True
```

---

## 9. 图

### 9.1 BFS

### 9.2 DFS

### 9.3 词梯问题建图

```python
def build_graph(filename):
    buckets = {}
    the_graph = Graph()
    with open(filename, "r", encoding="utf8") as file_in:
        all_words = file_in.readlines()
    for line in all_words:
        word = line.strip()
        for i, _ in enumerate(word):
            bucket = f"{word[:i]}_{word[i + 1:]}"
            buckets.setdefault(bucket, set()).add(word)

    # connect different words in the same bucket
    for similar_words in buckets.values():
        for word1 in similar_words:
            for word2 in similar_words - {word1}:
                the_graph.add_edge(word1, word2)

    return the_graph	
```

### 9.4 图判环

```python
# 有向图判环 拓扑排序
```

### 9.5 最短路径

```python
# Dijkstra

def dijkstra(e, s):
    """
    e:邻接表
    s:起点
    dis:从s到每个顶点的最短路长度
    """
    dis = defaultdict(lambda: float("inf"))
    dis[s] = 0
    q = [(0, s)]
    vis = set()
    while q:
        _, u = heapq.heappop(q)
        if u in vis:
            continue
        vis.add(u)
        for v, w in e[u]:
            if dis[v] > dis[u] + w:
                dis[v] = dis[u] + w
                heapq.heappush(q, (dis[v], v))
    return dis
```

```python
# Floyd
def floyd_warshall(graph):
    V = len(graph)
    dist = [row[:] for row in graph]  # 深拷贝初始图矩阵

    for k in range(V):        # 中间点
        for i in range(V):    # 起点
            for j in range(V):  # 终点
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    return dist
```

```python
# Bellman-Ford
class Edge:
    def __init__(self, u=0, v=0, w=0):
        self.u = u
        self.v = v
        self.w = w


INF = 0x3F3F3F3F
edge = []


def bellmanford(n, s):
    dis = [INF] * (n + 1)
    dis[s] = 0
    for i in range(1, n + 1):
        flag = False
        for e in edge:
            u, v, w = e.u, e.v, e.w
            if dis[u] == INF:
                continue
            # 无穷大与常数加减仍然为无穷大
            # 因此最短路长度为 INF 的点引出的边不可能发生松弛操作
            if dis[v] > dis[u] + w:
                dis[v] = dis[u] + w
                flag = True
        # 没有可以松弛的边时就停止算法
        if not flag:
            break
    # 第 n 轮循环仍然可以松弛时说明 s 点可以抵达一个负环
    return flag
```

### 9.6 最小生成树

```python
# Kruskal
def kruskal_heap(n: int, edges: List[Tuple[int, int, int]]) -> Tuple[int, List[Tuple[int, int, int]]]:
    """
    使用堆优化的Kruskal算法
    """
    # 使用优先队列
    heap = []
    for u, v, w in edges:
        heapq.heappush(heap, (w, u, v))
    
    uf = UnionFind(n)
    mst_weight = 0
    mst_edges = []
    
    while heap and len(mst_edges) < n - 1:
        w, u, v = heapq.heappop(heap)
        if uf.union(u, v):
            mst_weight += w
            mst_edges.append((u, v, w))
    
    if len(mst_edges) != n - 1:
        return -1, []
    
    return mst_weight, mst_edges
```

```python
# Prim
def prim_heap(n: int, edges: List[Tuple[int, int, int]]) -> Tuple[int, List[Tuple[int, int, int]]]:
    """
    Prim算法（邻接表+优先队列优化）
    :param n: 节点数
    :param edges: 边列表 [(u, v, w), ...]
    :return: (最小生成树总权重, 边列表)
    """
    # 构建邻接表
    adj = defaultdict(list)
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    
    # 初始化
    visited = [False] * n
    min_heap = []  # (weight, node, parent)
    mst_weight = 0
    mst_edges = []
    
    # 从节点0开始
    heapq.heappush(min_heap, (0, 0, -1))
    
    while min_heap and len(mst_edges) < n - 1:
        w, u, parent = heapq.heappop(min_heap)
        
        if visited[u]:
            continue
            
        visited[u] = True
        mst_weight += w
        
        if parent != -1:
            mst_edges.append((parent, u, w))
        
        # 将邻居加入堆
        for v, weight in adj[u]:
            if not visited[v]:
                heapq.heappush(min_heap, (weight, v, u))
    
    if len(mst_edges) != n - 1:
        return -1, []
    
    return mst_weight, mst_edges
```

### 9.7 拓扑排序

```python
def topological_sort(graph):
    indegree = defaultdict(int)
    result = []
    queue = deque()

    # 计算每个顶点的入度
    for u in graph:
        for v in graph[u]:
            indegree[v] += 1

    # 将入度为 0 的顶点加入队列
    for u in graph:
        if indegree[u] == 0:
            queue.append(u)

    # 执行拓扑排序
    while queue:
        u = queue.popleft()
        result.append(u)

        for v in graph[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)

    # 检查是否存在环
    if len(result) == len(graph):
        return result
    else:
        return None
```

### 9.8 关键路径

```python
from collections import defaultdict, deque

class Edge:
    def __init__(self, v, w):
        self.v = v	# 边的终点
        self.w = w  # 边的权重（活动耗时）

def topo_sort(n, G, in_degree):
    q = deque([i for i in range(n) if in_degree[i] == 0])
    ve = [0] * n
    topo_order = []

    while q:
        u = q.popleft()
        topo_order.append(u)
        for edge in G[u]:
            v = edge.v
            in_degree[v] -= 1
            if in_degree[v] == 0:
                q.append(v)
            if ve[u] + edge.w > ve[v]:
                ve[v] = ve[u] + edge.w

    # 判环：如果拓扑序列长度不等于 N，说明有环
    if len(topo_order) == n:
        return ve, topo_order
    else:
        return None, None

def get_critical_path(n, G, in_degree):
  	#	步骤 1: 拓扑排序 求 ve (最早开始时间)
    ve, topo_order = topo_sort(n, G, in_degree.copy())
    if ve is None:
        return -1, []

    maxLength = max(ve)	# 项目总工期
    vl = [maxLength] * n

    # 步骤 2: 反向推导 求 vl (最晚开始时间)
    for u in reversed(topo_order):
        for edge in G[u]:
            v = edge.v
            # vl[u] = min(vl[v] - w)
            if vl[v] - edge.w < vl[u]:
                vl[u] = vl[v] - edge.w

    # 步骤 3: 寻找关键活动并构建关键图
    activity = defaultdict(list)	# 关键路径组成的图
    for u in G:
        for edge in G[u]:
            v = edge.v
            e, l = ve[u], vl[v] - edge.w
            if e == l:
                activity[u].append(v)

    return maxLength, activity

# Main
n, m = map(int, input().split())
# 建图
G = defaultdict(list)
in_degree = [0] * n
for _ in range(m):
    u, v, w = map(int, input().split())
    G[u].append(Edge(v, w))
    in_degree[v] += 1

maxLength, activity = get_critical_path(n, G, in_degree)
if maxLength == -1:
    print("No")
else:
    print("Yes")
    print(f"Critical Path Length: {maxLength}")
    # 打印所有关键路径
    def print_critical_path(u, activity, path=[]):
        path.append(u)
        if u not in activity or not activity[u]:
          	# 从 u 出发没有关键活动了 → 当前路径结束，可以打印！
            print("->".join(map(str, path)))
        else:
            for v in sorted(activity[u]):
                print_critical_path(v, activity, path.copy())
        path.pop() # 让上一层调用继续尝试其他分支时，path 是干净的

    for i in range(n):
        if in_degree[i] == 0:
            print_critical_path(i, activity)
```

### 9.9 强连通单元

```python
# Kosaraju
def dfs1(u):
    vis[u] = True
    for v in g[u]:
        if vis[v] == False:
            dfs1(v)
    s.append(u)


def dfs2(u):
    color[u] = sccCnt
    for v in g2[u]:
        if color[v] == False:
            dfs2(v)


def kosaraju(u):
    sccCnt = 0
    for i in range(0, n):
        if vis[i] == False:
            dfs1(i)
    for i in range(n-1, -1, -1):
        if color[s[i]] == False:
            sccCnt = sccCnt + 1
            dfs2(s[i])
```

```python
# Tarjan

dfn = [0] * N
low = [0] * N
dfncnt = 0
s = [0] * N
in_stack = [0] * N
tp = 0
scc = [0] * N
sc = 0  # 结点 i 所在 SCC 的编号
sz = [0] * N  # 强连通 i 的大小


def tarjan(u):
    low[u] = dfn[u] = dfncnt
    s[tp] = u
    in_stack[u] = 1
    dfncnt = dfncnt + 1
    tp = tp + 1
    i = h[u]
    while i:
        v = e[i].t
        if dfn[v] == False:
            tarjan(v)
            low[u] = min(low[u], low[v])
        elif in_stack[v]:
            low[u] = min(low[u], dfn[v])
        i = e[i].nex
    if dfn[u] == low[u]:
        sc = sc + 1
        while s[tp] != u:
            scc[s[tp]] = sc
            sz[sc] = sz[sc] + 1
            in_stack[s[tp]] = 0
            tp = tp - 1
        scc[s[tp]] = sc
        sz[sc] = sz[sc] + 1
        in_stack[s[tp]] = 0
        tp = tp - 1
```


---

## 10. 字符串

### 10.1 马拉车算法-最长回文子串

```python
d1 = [0] * n
l, r = 0, -1
for i in range(0, n):
    k = 1 if i > r else min(d1[l + r - i], r - i + 1)
    while 0 <= i - k and i + k < n and s[i - k] == s[i + k]:
        k += 1
    d1[i] = k
    k -= 1
    if i + k > r:
        l = i - k
        r = i + k
        
# 或可插入成#a#b#a#的形式直接计算d1
d2 = [0] * n
l, r = 0, -1
for i in range(0, n):
    k = 0 if i > r else min(d2[l + r - i + 1], r - i + 1)
    while 0 <= i - k - 1 and i + k < n and s[i - k - 1] == s[i + k]:
        k += 1
    d2[i] = k
    k -= 1
    if i + k > r:
        l = i - k - 1
        r = i + k
```

### 10.2 KMP算法

```python
""""
compute_lps 函数用于计算模式字符串的LPS表。LPS表是一个数组，
其中的每个元素表示模式字符串中当前位置之前的子串的最长前缀后缀的长度。
该函数使用了两个指针 length 和 i，从模式字符串的第二个字符开始遍历。
"""
def compute_lps(pattern):
    """
    计算pattern字符串的最长前缀后缀（Longest Proper Prefix which is also Suffix）表
    :param pattern: 模式字符串
    :return: lps表
    """

    m = len(pattern)
    lps = [0] * m  # 初始化lps数组
    length = 0  # 当前最长前后缀长度
    for i in range(1, m):  # 注意i从1开始，lps[0]永远是0
        while length > 0 and pattern[i] != pattern[length]:
            length = lps[length - 1]  # 回退到上一个有效前后缀长度
        if pattern[i] == pattern[length]:
            length += 1
        lps[i] = length

    return lps

def kmp_search(text, pattern):
    n = len(text)
    m = len(pattern)
    if m == 0:
        return 0
    lps = compute_lps(pattern)
    matches = []

    # 在 text 中查找 pattern
    j = 0  # 模式串指针
    for i in range(n):  # 主串指针
        while j > 0 and text[i] != pattern[j]:
            j = lps[j - 1]  # 模式串回退
        if text[i] == pattern[j]:
            j += 1
        if j == m:
            matches.append(i - j + 1)  # 匹配成功
            j = lps[j - 1]  # 查找下一个匹配

    return matches


text = "ABABABABCABABABABCABABABABC"
pattern = "ABABCABAB"
index = kmp_search(text, pattern)
print("pos matched：", index)
# pos matched： [4, 13]
```

