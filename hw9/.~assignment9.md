# Assignment #9: Mock Exam立冬

Updated 1856 GMT+8 Nov 7, 2025

2025 fall, Complied by <mark>陈涵绅 2400011768</mark>

## 1. 题目

### M02255: 重建二叉树

> http://cs101.openjudge.cn/practice/02255/

思路：

考虑通过递归方法解决，在中序遍历中，根节点左右两侧即为左右子树的中序遍历。而找根节点只需从前序遍历找第一个就行了。 

代码

```python
class TreeNode:
    def __init__(self, val, left = None, right = None):
        self.val = val
        self.left = left
        self.right = right

def Rebuild_Tree(preOrder, inOrder):
    root = TreeNode(preOrder[0])
    def building(preOrder, inOrder, curParent):
        rootVal = preOrder[0]
        rootIndex = inOrder.find(rootVal)
        leftInOrder = inOrder[:rootIndex]
        rightInOrder = inOrder[rootIndex + 1:]
        leftPreOrder = preOrder[1:1+len(leftInOrder)]
        rightPreOrder = preOrder[1+len(leftInOrder):]
        if leftInOrder:
            curParent.left = TreeNode(leftPreOrder[0])
            building(leftPreOrder, leftInOrder, curParent.left)
        if rightInOrder:
            curParent.right = TreeNode(rightPreOrder[0])
            building(rightPreOrder, rightInOrder, curParent.right)

    building(preOrder, inOrder, root)
    ans = []
    def postOrder(node):
        if not node:
            return
        postOrder(node.left)
        postOrder(node.right)
        ans.append(node.val)
    postOrder(root)

    print(''.join(ans))

try:
    while True:
        preOrder, inOrder = input().split()
        Rebuild_Tree(preOrder, inOrder)
except EOFError:
    pass


```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignment9.assets/image-20251108213814135.png" alt="image-20251108213814135" style="zoom:50%;" />

---

### M02774: 木材加工

> http://cs101.openjudge.cn/practice/02774/

思路：

直接的二分查找，感觉像以前的月度规划的题。直接套模板。

代码

```python
def max_length(woods, target):
    if sum(woods) < target:
        return 0
    ri = max(woods)
    le = 1
    def cutting_nums(length):
        count = 0
        for wood in woods:
            count += wood//length
        return count

    while ri - le > 1:
        mid = (ri + le) // 2
        nums = cutting_nums(mid)
        if nums >= target:
            le = mid
        if nums < target:
            ri = mid
    return le

N, K  = map(int, input().split())
woods = []
for _ in range(N):
    woods.append(int(input()))
print(max_length(woods, K))
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignment9.assets/image-20251108213959360.png" alt="image-20251108213959360" style="zoom:50%;" />

---

### M02788: 二叉树（2）

> http://cs101.openjudge.cn/practice/02788/

思路：

感觉像数学上的问题，为了避免复杂度问题不能用循环。

代码

```python
def Nodes_in_the_tree(target, nodesNum):
    layers = 1
    lastLayerNodes = 1
    while nodesNum > lastLayerNodes:
        nodesNum -= lastLayerNodes
        layers += 1
        lastLayerNodes *= 2
    lastLayerRemain = nodesNum
    targetLayers = 1
    targetLastLayerNodes = 1
    while target > targetLastLayerNodes:
        target -= targetLastLayerNodes
        targetLayers += 1
        targetLastLayerNodes *= 2
    targetLastLayerRemain = target
    fullLayers = layers - targetLayers
    fullLayersNodes = 2**(fullLayers)
    lastLayerTargetNodes = lastLayerRemain - (targetLastLayerRemain-1) * fullLayersNodes
    if lastLayerTargetNodes > 0:
        if lastLayerTargetNodes > fullLayersNodes:
            return (fullLayersNodes - 1 + fullLayersNodes)
        else:
            return (fullLayersNodes - 1 + lastLayerTargetNodes)
    else:
        return (fullLayersNodes - 1)

while True:
    m, n = map(int, input().split())
    if m == 0 and n == 0:
        break
    print(Nodes_in_the_tree(m, n))
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignment9.assets/image-20251108214126178.png" alt="image-20251108214126178" style="zoom:50%;" />

---

### M04081: 树的转换 

> http://cs101.openjudge.cn/practice/04081/


思路：

初步考虑的就是通过`du`过程模拟建两个树的过程，依次记录每一个高度取`max`值。这里二叉树的构建需要循环检测每一个节点是否存在兄弟节点，直到取到`None`然后连接。

我用了一个`pDepth`的值记录二叉树中子节点离上一个父节点的深度。

代码

```python
class TreeNode:
    def __init__(self, parentDepth = 0, left=None, right=None, parent = None):
        self.left = left
        self.right = right
        self.parent = parent
        self.pDepth = parentDepth

def tree_transform(s):
    h1 = 0
    h2 = 0
    curh1 = 0
    curh2 = 0
    root = TreeNode(0)
    curNode = root

    for act in s:
        if act == 'd':
            curh1 += 1
            if curNode.left == None:
                curNode.left = TreeNode(1)
                curNode.left.parent = curNode
                curNode = curNode.left
            else:
                count_depth = 2
                curNode = curNode.left
                while curNode.right:
                    count_depth += 1
                    curNode = curNode.right
                curNode.right = TreeNode(count_depth)
                curNode.right.parent = curNode
                curNode = curNode.right
            curh2 += curNode.pDepth
        if act == 'u':
            curh1 -= 1
            for _ in range(curNode.pDepth):
                curNode = curNode.parent
                curh2 -= 1

        h1 = max(h1, curh1)
        h2 = max(h2, curh2)

    print(f"{h1} => {h2}")

tree_transform(input())

```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignment9.assets/image-20251109000933393.png" alt="image-20251109000933393" style="zoom:50%;" />

---

### M04117: 简单的整数划分问题

dfs, dp, http://cs101.openjudge.cn/practice/04117/

思路：

强烈谴责测试样例没给多组数据，搞得我以为WA是程序编错了调了半小时……因为是考试所以当时直接用记忆化搜索写了，也可以改dp的思路。

代码

```python
def intDivide(n):
    if n == 0:
        print(0)
        return
    mem = {}
    def child_divide(num, limit):
        if num == 0:
            return 1
        if (num, limit) in mem:
            return mem[(num, limit)]
        total = 0
        for i in range(limit, 0, -1):
            if num-i <= i:
                newLimit = num-i
            else:
                newLimit = i

            total += child_divide(num-i, newLimit)

        mem[(num, limit)] = total

        return total

    ans = child_divide(n, n)
    print(ans)

while True:
    try:
        n = int(input())
        intDivide(n)
    except EOFError:
        break

```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignment9.assets/image-20251108223516523.png" alt="image-20251108223516523" style="zoom:50%;" />

---

### M04137:最小新整数

> monotonous-stack, http://cs101.openjudge.cn/practice/04137/

思路：

经典的单调栈问题，这里需要考虑从左往右入栈，之后保持栈的单调性就行了。具体的看代码。

代码

```python
def min_new_int(num: int, k: int)-> int:
    raw_list = list(map(int, str(num)))
    stack = [raw_list.pop(0)]
    for item in raw_list:
        if item > stack[-1] or k==0:
            stack.append(item)
        else:
            while stack and k>0:
                if stack[-1] <= item:
                    break
                stack.pop()
                k -= 1
            stack.append(item)
    for _ in range(k):
        stack.pop()
    return int("".join(map(str, stack)))

n = int(input())
for _ in range(n):
    num, k = map(int, input().split())
    print(min_new_int(num, k))
```

代码运行截图 <mark>（至少包含有"Accepted"）</mark>

<img src="assignment9.assets/image-20251109005121735.png" alt="image-20251109005121735" style="zoom:50%;" />

---

## 2. 学习总结和收获

> 如果作业题目简单，有否额外练习题目，比如：OJ“计概2025fall每日选做”、CF、LeetCode、洛谷等网站题目。

还在期中考试中，这几个题目都相对比较简单，因为要照顾期中考试所以没分出什么时间照顾多余的题目。感觉自己树这一部分已经掌握的很熟练了。



